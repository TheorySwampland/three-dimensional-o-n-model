# 自适应读数上的双端中心化

**研究推导，待复核。** 针对解析参照可能有负质量的情形。用[无分母子式](../leaf/minor.md)及[带号矩形](../leaf/rectangle.md)的符号约定。这里直接移动测试函数，可允许中心记录是一大组字母，不以最小原子概率支付每一步。

在任一有限记录上，记 $P$ 为真实概率，$Q$ 为质量一的实带号测度。二者在各个所用的联合表上有相容边缘。固定 $\delta>0$，记
$$
    D=\frac{Q-P}{\delta},\quad m=(P+|Q|)/2,\qquad
       A=\left\|\frac{dD}{dm}\right\|_{L^p(m)},\qquad
               1<p\le2,\quad p'=\frac{p}{p-1}.
$$
$|Q|$ 为本表原子绝对值。真实概率如有零项，条件期望可取任意保持上界的版本。以下 $E$ 均用 $P$。

## 双端测试

设三组记录 $X,Y,Z$，$Y$ 是公共记录，$X,Z$ 是两端。对 $f=f(X,Y),g=g(Z,Y)$，$|f|,|g|\le1$，设
$$
       \mathcal J(f,g;Y)=D\big((f-E[f\mid Y])(g-E[g\mid Y])\big).
$$
由 $D$ 的边缘性，可在任何包含这些记录的表上读。记 $N(P)$ 为[二阶子式 (1)](../leaf/minor.md#无需正性的分隔量)的半次量，$N(Q)$ 同理。则
$$
       \boxed{\qquad
          |\mathcal J(f,g;Y)|
                  \le C\left(\frac{N(P)+N(Q)}{\delta}
                                        +\delta^{p-1} A^p\right).
             \qquad}                                               \tag{1}
$$
$A$ 可从一张更大的联合表读取。常数不依赖报告的字母数以及任一端的体积。

证明时先用整张表投影到 $Y$，记 $M_y=m(Y=y)$，$b_y=M_y^{-1}\delta |D|(Y=y)$，无质量项略去。由 Jensen
$$
             0\le b_y\le2,\qquad \sum_y M_y b_y^p\le\delta^p A^p .
$$
在 $b_y>1/4$ 的部分直接用 $4|D|$。其余部分 $P(y),Q(y)$ 均与 $M_y$ 同阶，且 $|Q|(Y=y)\le2M_y$。写 $f_0=f-E[f\mid Y]$，$g_0$ 同理，省略右侧固定的 $y$。对 $Q$ 有
$$
       Q(f_0g_0;y)Q(y)
          =\langle f_0\otimes g_0,D_y(Q)\rangle
                               + Q(f_0;y)\, Q(g_0;y) ,
$$
$D_y$ 在此表示二阶子式。最后一项除以 $Q(y)$ 后至多 $C M_y b_y^2$，因两因子的 $P$ 值为零。首项除以 $Q(y)$ 后至多
$$
             C\min\{M_y,\|D_y(Q)\|_1/M_y\}
                      \le C \|D_y(Q)\|_1^{1/2}.
$$
同样处理 $P$，求和并除以 $\delta$ 得 (1)。

还有一个通用估计。对任何 $|H|\le1$，
$$
      |D(H)|\le C A\,(E|H|)^{1/p'}+C\delta^{p-1}A^p .              \tag{2}
$$
在 $\delta|dD/dm|\le1/2$ 上 $m\le 2P$，可用 Hölder。其余部分 $|D|$ 质量至多 $C\delta^{p-1}A^p$。两式均能把 $A$ 换成任何上盖。

## 一次局部细化

令 $U=(U_1,\ldots,U_l)$ 为新记录。设给定 $U,Y,Z$ 后 $X$ 可由 $(U,Y)$ 通过同一个私有核生成，对 $P,Q$ 的要求是准确的联合表乘积公式。若仅增添资料，可将 $X$ 本身列入 $U$。取 $E[f\mid Y]=0$，置
$$
               a(U,Y)=E[f\mid U,Y],\qquad |a|\le1,\qquad
                                E[a\mid Y]=0 .
$$
私有核按原规则在全部输入定义，即使出现 $P$ 不见的输入亦然。令 $Y_i=(Y,U_1,\ldots,U_{i-1})$，取
$$
                       a_i=E[a\mid Y_{i+1}]-E[a\mid Y_i].
$$
在 $P$ 不见的输入上可让最后一项使用 $a$ 自己的值。定义
$$
       e=E\left\|P(U,Z\mid Y)-
                          P(U\mid Y)P(Z\mid Y)\right\|_1 .
$$
有
$$
    \boxed{\quad
       \mathcal J(f,g;Y)=\sum_{i=1}^l \mathcal J(a_i,g;Y_i)
              + O\left(l\big(A e^{1/p'}+\delta^{p-1}A^p\big)\right).
           \quad}                                                  \tag{3}
$$
这里 $A$ 只在 $(U,Y,Z)$ 上需要。因为 $\sum_i a_i=a$，且 $a_i$ 已在 $Y_i$ 下中心化，余项只须对
$$
              \sum_i D\big(a_i(E[g\mid Y_i]-E[g\mid Y])\big)
$$
用 (2)，由平均全变差收缩即得。所有实际读数都有正底时无版本问题。如 $P(Y=y)=0$ 而 $Q$ 可见，第一项历史应取 $E[a\mid Y=y]=0$，且 $a$ 沿用 $f$ 的私有核生成值。

## 用整份同层记录作条件的版本

若有一个恒等分解
$$
        a=\sum_i h_i(U,Y),\qquad E[h_i\mid Y,U_{I_i^c}]=0,\qquad
               \sum_i\|h_i\|_\infty\le L,
$$
其中 $I_i$ 是新位置的活动组，则
$$
    \left|\mathcal J(f,g;Y)
          -\sum_i\mathcal J(h_i,g;\,Y,U_{I_i^c})\right|
                \le C L (A e^{1/p'}+\delta^{p-1}A^p).              \tag{4}
$$
证明与 (3) 相同。这里要求分解至少在 $P$ 支撑上成立，在其余部分只需伴随上盖，按 (2) 用 $E|H|=0$ 处理即可。零项时可将 $L$ 换成 $1+L$。对后一种使用，常数包含 $1+L$，下文均取 $L\ge1$。

与 (3) 相比，(4) 中一处小活动组之外的全部新记录都保留在条件内。[几何报告壳](../leaf/shell.md)可用的分隔层因而较多。仅由单格正底得到的 $L$ 可按所动体积指数增长，要在长路径上使用，需要更低的代价。

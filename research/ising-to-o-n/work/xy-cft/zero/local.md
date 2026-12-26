# 平面及带的有号预测只需极限核平方可积

**条件定理，研究推导待复核。** 三维最近邻 XY 在 $\beta_\chi$ 自由态的磁高斯列上，假定原格 $X_s/X_R\lesssim(s/R)^p$、$1\le s\le R$，某个 $p>0$，并只要求极限单色核 $c\in L^2_{\rm loc}$。则[实际平面断开](plane.md)及[中间带](strip.md)的有号磁预测上界成立。即
$$
        G_{-\Pi_R}(f_R,f_R)
                    \le G(f_R-b_R,f_R-b_R)+o(R^3 X_R)
$$
仍可用上述两文的全部测试。这里不需要[胞尺度法](unbounded.md)在极限上使用的严格小于三半的幂上界，也不限制原格二点平方和。证明将[混合密度估计](mixed.md)用于每一枚形式收缩。

## 局部平方核

保留[分离矩 (7)](pair.md#分离矩的全部内容)的记号，用[混合估计 (1)](mixed.md)的 $d$。固定非负连续紧支 $w$。可选连续、有限秩、半正定且逐点非负的核 $K$，沿一列满足
$$
 \begin{aligned}
        H_K&=K(V,V)-E K(V,V)\longrightarrow S(w)\quad\text{于 }L^2,\\
        &\sup_x\int K(x,y)\,dy=o(1),\\
        &0\le(KdK)(x,y)\lesssim 1,\qquad
                       (KdK)(x,y)\to0\quad(x\ne y).
 \end{aligned}                                                      \tag{1}
$$
第一行的 $V=XX'+YY'$ 及 $S={:X^2:}+{:Y^2:}+{:X'^2:}+{:Y'^2:}$ 在两份独立的高斯磁场上读取。事实上直接取[有限秩逼近](remove.md#算子范数趋零的有限秩核)，其原核为
$$
         \sqrt{w(x)}\,k_h(x-y)\sqrt{w(y)},\qquad
         k_h(v)=\rho_h(v)c(v)/M_h,\quad M_h=\int \rho_h c^2 ,
$$
$\rho_h$ 为固定紧支自卷积的 $h$ 尺度核。按[平方恢复](square.md#核的选取)，有 $M_h\to\infty$、$\|k_h\|_1\lesssim M_h^{-1/2}$ 和 $\|k_h\|_2^2\lesssim(h^3 M_h)^{-1}$。于是
$$
       \sup_x (k_h*d*k_h)(x)
          \le \|k_h\|_2^2\int_{|v|\le C h} d(v)\,dv\lesssim1 .
$$
最后一步由 $d$ 的上盖性质及 $\rho_h$ 在原点附近有正下界。固定 $x\ne0$ 时又由行和控制到零。作有限秩逼近时可保持核逐点非负及支撑宽度为 $O(h)$。固定 $h$，先将 $c$ 用光滑非负正定核卷积，再用非负分割单位作一致插值。前一步仍用相同卷积上界，后一步因 $d$ 可积也保持 (1)。

## 每一枚形式收缩都消失

取有限维实向量表 $\phi$ 使 $K(x,z)=\langle\phi(x),\phi(z)\rangle$。记
$$
      a_i=\int\phi\,dA_i,\qquad x=\sum_i \xi_i a_i,\qquad
      B=\iint \phi(y)\phi(u)^{\mathsf T}N(dy,du).
$$
$\xi_i$ 是独立公平符号。$B$ 是将 $\phi$ 作用到形式变量 $\eta$ 后的协方差阵。断言对每个有限 $k$，沿 (1) 有
$$
           \|B\|_{\rm HS}\longrightarrow0,\qquad
           x^{\mathsf T}B^l x\longrightarrow0\quad(l\ge1)
                                \qquad\text{于 } L^k .               \tag{2}
$$
幂 $l$ 任意固定。第一式按 $\operatorname{tr}(B^2)$ 展开，取任意整数次幂。把所有 $N$ 替换为 $d$ 只损失阶数常数，这是[密度矩的积分方法](mixed.md#积分核的推论)。于是上盖是常数倍
$$
                  \left(\int(KdK)(y,u)d(y-u)\,dy\,du\right)^j
$$
于 $2j$ 阶，由 (1) 及支配收敛趋零。

第二式用 $F_l=K(NK)^l$、$L_l=K(dK)^l$。对 $l\ge2$，$\sup |L_l|\to0$，因为前面 $KdK$ 有界，而每个余下的 $dK$ 行列和都趋零。故按[混合估计 (4)](mixed.md#积分核的推论)，对 $a=1,2$ 均有
$$
                      E\int F_l^j\,dJ_a\longrightarrow0
                                \qquad(j\ge1,\ l\ge1).
$$
其中 $l=1$ 用支配收敛。两份 $J_a$ 的总量有所有固定阶矩，故 $\int F_l\,dJ_1$、$\int F_l^2\,dJ_2$ 也趋零于所有固定阶均值。确实先将积分的幂按 Jensen 压到被积函数上，余下总质量的幂在联合测度 $d\mathbb P\,dJ_a$ 下用 Cauchy 即可。

按圈号展开 $x^{\mathsf T} B^l x$，同号项之和是 $\int F_l\,dJ_1$。异号项系数平方和由
$$
      \sum_{i\ne j}\left|\int F_l(y,u) A_i(dy) A_j(du)\right|^2
                                              \le \int F_l^2\,dJ_2
$$
控制。按独立符号用二次多项式的矩界，证明 (2)。虽然 $B$ 可以不半正定，每个 $F_l$ 都逐点非负，所用密度上盖全部是正测度比较。

## 消去形式变量

置
$$
                Y=|x|^2+\operatorname{tr} B-E K(V,V) .
$$
由[形式母函数 (7)](unbounded.md#逐个固定阶吸收误差)，对任意固定 $n\ge2$ 有
$$
       \left|\mathscr B(H_K^n)-E\beta Y^n\right|
                        \le o(1)(1+\|Y\|_{L^n}^{n-2}) .
$$
因为每个误差项至少少两枚 $Y$，余下因子是 (2) 中的量或 $B$ 的高阶迹，均在任意固定阶均值下趋零。固定 $K$ 时 $Y$ 的所有矩存在，由[总质量界 (6)](pair.md#微小圈的剩余正测度)和符号和得到。先用 $\beta=1$ 和对应的无限制泛函，对每个偶数 $n$ 吸收右侧，得 $\|Y\|_{L^n}$ 一致有界。再用任一筛选，$E\beta Y^n\to\mathscr B(S(w)^n)$，零阶、一次直接成立。因此 $\mathscr B$ 对 $S(w)$ 的每个多项式平方非负。由[半图保号的最后一步](unbounded.md#传到半图)得到结论。

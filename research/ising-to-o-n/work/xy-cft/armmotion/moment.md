# 任意平移截锥的模对数一阶矩

**研究推导，待复核。** 在[物理网](boost.md)上取任一磁聚点和同一物理空间，无 W 或直臂取等假设。对任意实紧支光滑磁窗 $\xi=\Phi^i(f)\Omega$，以及不要求位于窗外的截锥
$$
           C(c)=\{0<s=t-z<1/c,\quad v=t+z>x^2/s\},\qquad c>0 ,
$$
有
$$
          \boxed{\quad
          \langle\xi,|\log\Delta_{\mathcal F(C(c))}|\xi\rangle
                                                           <\infty .
               \quad}                                               \tag{1}
$$
所有这些期望都按二次型读取。允许对截锥作任意 Poincaré 变换。关键是抛物线的锚点也随 $c$ 移动。下面给出正反向平移后的统一形式域，不从一张固定光面的公式直接跨到其它光面。

## 两根生成元的共同形式域

用[光面切口](../pulserow/profile.md#仿射剖面和半侧模群)的 $q=z-t,\ v=z+t$。记
$$
 \begin{aligned}
  W_\lambda&=\Gamma_+(\lambda y^2)
     =\{0<q<1/\lambda,\ v>x^2/(1/\lambda-q)\},\qquad \lambda>0,\\
  W_0&=\{q>0,v>0\},\qquad
  K_\lambda=-(2\pi)^{-1}\log\Delta_{\mathcal F(W_\lambda)},\qquad
  T(u)=e^{-iuP},\quad P\ge0.
 \end{aligned}
$$
$T$ 为增加 $q$ 的零平移，$W_\lambda$ 的公式由对横坐标取二次上确界得到。$Q\ge0$ 为同一切口记号的二次剖面平移生成元。由该文 (3)、(4) 及[全部物理光面群](../fixed/sector.md)的时间反演版本，
$$
          e^{itK_\lambda}
                   =e^{i\lambda(1-e^t)Q}e^{itK_0},
               \qquad JQJ=Q,\quad JPJ=P,                           \tag{2}
$$
其中 $J$ 是 $W_0$ 的模共轭。$Q$ 与增加 $v$ 的平移强对易。$e^{itK_0}$ 把 $q$ 缩为 $e^{-t}q$，把 $v$ 放大为 $e^tv$。

以 $|A|[\eta]$ 记自伴 $A$ 的绝对一阶矩。若 $|K_0|[\eta]$ 有限，则
$$
       |K_\lambda|[\eta]<\infty\ \Longleftrightarrow\,
                      Q[\eta]<\infty,\qquad
         K_\lambda[\eta]=K_0[\eta]-\lambda Q[\eta].                  \tag{3}
$$
确实由联合使用单个算子的谱定理和非负积分，
$$
       \int_{\mathbb R}\!\frac{\|(e^{itA}-1)\eta\|^2}{t^2}\,dt
                    =2\pi\,|A|[\eta].
$$
积分外尾总是有限。对 (2) 用三角不等式和反向三角不等式，零点附近变量 $\lambda(1-e^t)$ 与 $t$ 成正比且有有界双向导数，即得等价性。对有绝对一阶矩的算子，$\|(e^{itA}-1)\eta\|=o(\sqrt{|t|})$，用 $|e^{ix}-1|^2\le C|x|$ 及支配收敛即可。故 (2) 的矩阵元在零点作差商时交叉项为 $o(t)$，给最后一式。这个推导不要求 $\eta$ 在任一整阶算子域中。

## 沿另一光方向搬运二次矩

对标准代数 $M\subset N$，有
$$
      (u+\Delta_M)^{-1}\le (u+\Delta_N)^{-1}\quad(u>0).
$$
这是 Tomita 图包含和预解式的变分公式。积分 $0<u<1$ 得 $\log(1+\Delta_M^{-1})\le\log(1+\Delta_N^{-1})$。对对易子反用得 $\log(1+\Delta_N)\le\log(1+\Delta_M)$。两式相减即给绝对一阶矩有限时的 $K_M\le K_N$，并可在只有上、下各一份控制时先分别传递两半。以上都按谱形式积分。

若 $|K_0|[\eta],P[\eta],Q[\eta]$ 有限，则
$$
             \boxed{\qquad
               \sqrt{Q[T(u)\eta]}
                     \le \sqrt{Q[\eta]}+|u|\sqrt{P[\eta]}
                    \qquad(u\in\mathbb R).
                     \qquad}                                       \tag{4}
$$
先取 $u>0$，置 $\lambda'=\lambda/(1+u\lambda)$。由开区公式
$$
                   T(u)\cdot\mathcal F(W_\lambda)
                      \subset \mathcal F(W_{\lambda'})
                      \subset\mathcal F(W_0) .
$$
在 $T(u)\eta$ 上，首个代数的模对数绝对一阶矩由 (3) 有限。末个也有限，因为
$$
             T(-u)e^{itK_0}T(u)=T((e^{-t}-1)u)e^{itK_0}.
$$
用 (3) 的证明，得 $K_0[T(u)\eta]=K_0[\eta]+uP[\eta]$。故由两半的单调性，中间代数的模对数绝对一阶矩仍有限。再用 (3) 得 $Q[T(u)\eta]$ 有限，且
$$
               \lambda'Q[T(u)\eta]\le\lambda Q[\eta]+uP[\eta].
$$
在 $\lambda>0$ 上取最小上界即得 (4)，某一项为零时取极限。$J$ 反向平移 $T$，保 $P,Q$，反转 $K_0$，故对 $J\eta$ 用正向结论即得负向。这里与[能量测度的运输](../action/cost.md#能量测度的移动)的二次代价一致，只需实抛物线，不必先构造整份耦合。

## 真实局部向量

用到的 $\xi$ 可推广到一切满足以下两项的向量。

* 在某个有界时空开片 $O$ 的真空 Tomita 图内，即 $(\xi,\xi^\sharp)$ 属于 $\{(A\Omega,A^*\Omega):A\in\mathcal F(O)\}$ 的闭包。
* 是物理 Poincaré 作用的光滑向量。

其中实光滑磁窗有 $\xi^\sharp=\xi$。事实上紧支 Gevrey 磁窗用[指数及有限差商](../fixed/entire.md#闭场与原格代表)和[有界磁区的提升](../equality/orthant.md#从小磁区到共同作用)，普通光滑窗在原开区内部用 Gevrey 近似。平移及 Lorentz 光滑性由测试函数作用及真空二点分布连续性给出。有限词的复线性组合也同样可用，只须同时取反序共轭词。

将 $O$ 用一份增加 $q$ 和 $v$ 的平移搬入某个 $W_{\lambda_0}$，先选 $q$ 位移使 $q>0$，再取 $\lambda_0$ 小和 $v$ 位移大即可。记搬后的向量为 $\eta$。Tomita 图给 $\|\Delta_{\mathcal F(W_{\lambda_0})}^{1/2}\eta\|=\|\xi^\sharp\|$，故 $\log(1+\Delta_{\mathcal F(W_{\lambda_0})})$ 的期望有限。另一半由 $W_0$ 的上盖及几何推进的光滑性。于是由 (3) 得 $Q[\eta]<\infty$。撤去 $v$ 位移不改此项，撤去 $q$ 位移用 (4)。所有平移后的向量都保持几何光滑性，故
$$
                     Q[T(u)\xi]<\infty\qquad(u\in\mathbb R).
$$
因 $C(c)=T(-1/c) W_c$，在 $T(1/c)\xi$ 上使用 (3) 即得 (1)。还给出
$$
  -\frac1{2\pi}\langle\xi,\log\Delta_{\mathcal F(C(c))}\xi\rangle
         =K_0[\xi]+c^{-1}P[\xi]-c\,Q[T(1/c)\xi] .                  \tag{5}
$$
特别，$c$ 留在正紧区间时绝对一阶矩有共同上界，由 (2) 的平方差积分、(4) 及几何推进即可。对任意固定 Poincaré 变换将向量及局部图同移，假设不变。未由这些式子单独断言 $c\downarrow0$ 时的极限有限。

# 六次及更高谐波的二次体增压

**研究推导，待复核。** 三维最近邻零场单位球面，固定 $N\ge4$，$m_*(\beta)=0$。把[四次谐波增压](../response/entropy.md#四次谐波及定心参数)在非零频率上同二次谐波的红外界配对。四次谐波在低频子空间的平方幂已经超过可求和门槛，由此从六荷开始可直接用二次上界。

## 体增压

取任意内部正交二轴 $X,W$，$z_i=X_i+\mathrm i W_i$，$\mu$ 为偶周期图原律，$V$ 为体积。固定整数 $k\ge6$。有
$$
   \boxed{\quad
         P_{\Re z^k}(v)=\lim_{V\to\infty}
                 V^{-1}\log\mu e^{v\sum_i\Re z_i^k}
                         \le C_{k,N,\beta}v^2\qquad (v\in\mathbb R).
        \quad}                                                       \tag{1}
$$
只需在立方图上证，有界最近邻作用的齐次压强与边长趋于无穷的顺序无关。实部换成任意固定相位后的实部同样成立。由[逐点棋盘比较](../centerstep/repeat.md#三维中两个独立副本)，实的非齐次表 $v_i$ 可用 $C\sum_i v_i^2+o(V)$ 作对数上界，余项对表一致。

取
$$
      F_i=\Re z_i^2,\qquad B_i=\Re (z_i')^4 ,
$$
撇号表示第二份独立球面图。两者都可单独换成虚部，分别是第一或第二份的固定转动。取 $a=0.193,\ e=5a/2-3a^2>1/3$。由[二次读数的分解](../centerstep/repeat.md#四次谐波)及[易平面幂](../centerstep/join.md)，$F$ 的齐次体增压至多为 $C|v|^{1/(1-a)}$。$B$ 的相应幂为 $1/(1-e)$。另对 $F$ 及所有确定零和表 $w$ 有
$$
              \log\mu e^{w\cdot F}\le C (w,(-\Delta)^{-1}w)
$$
由[单点二次式的酉伸缩](../center/dilate.md)得到。

令 $\nu$ 是两份自旋的任意联合概率，假定相对于两份原律乘积的每点熵上极限不超过 $0<d\le1$。置
$$
       q=d^{1/3},\qquad
       Q=\mathbf1_{\{\sqrt{-\Delta}<q\}},\qquad J=I-Q.
$$
按[低秩投影估计 (2)](../response/entropy.md#任意低秩投影)，
$$
 \begin{aligned}
       \limsup V^{-1}\nu\|Q F\|^2&\le C d^{2a},\\
       \limsup V^{-1}\nu\|Q B\|^2&\le C d^{2e},\\
       \limsup V^{-1}\nu(JB,(-\Delta)^{-1}JB)&\le C .
 \end{aligned}                                                       \tag{2}
$$
所引文的低秩证明只用齐次实场幂及棋盘，适用于任意 $0<e<1/2$，不要求给 $B$ 的零和源上界。具体地，对秩比例 $b$ 的投影在像空间取半径 $1/2$ 的网。单个单位方向以 $s\sqrt V$ 测试，指数矩对数至多 $C V|s|^{1/(1-e)}+o(V)$，故投影范数超过 $x\sqrt V$ 的概率至多 $\exp(C b V-c V x^{1/e}+o(V))$。熵变分给平方期望除以 $V$ 后的上界 $C(d+b)^{2e}$。在 $2^j q\le\sqrt{-\Delta}<2^{j+1}q$ 的频段用此上界，乘逆拉普拉斯后每段至多付 $C(2^j q)^{6e-2}$，因 $6e-2>0$，求和给 (2) 末式。

在低频上用 Cauchy，高频上给定第二份，用 $\pm s JB$ 作第一份的源。条件熵的平均不超过总熵，故
$$
          \limsup V^{-1}|\nu(F\cdot B)|
                 \le C d^{a+e}+d/s+C s\le C'\sqrt d
                                                               \tag{3}
$$
取 $s=\sqrt d$，且 $a+e>1/2$。由实际倾斜的熵变分，取子列使每点熵收敛，熵极限为零时令 $d\downarrow0$，大于一用读数有界，得到
$$
     \limsup V^{-1}\log\mathbb E e^{v F\cdot B}
               \le \sup_{d\ge0}\{C |v|\sqrt d-d\}\le C' v^2 .
                                                                    \tag{4}
$$
实部与虚部分开用 Cauchy，$F\cdot B$ 可换成 $\sum_i\Re(z_i^2(z'_i)^4)$。

## 在同一份标签上降两次

取 $l$ 枚原格标签，各为某点的 $z$ 或 $\bar z$，允许重复。将全部标签同时取 $j$ 次幂后的乘积原律均值记为 $c_j$。由[整倍复制 (1) 后的降次式](../centerstep/repeat.md#有限图的标签)，这些数均在 $[0,1]$，且
$$
         c_k^{2/k}\le C_k^l c_2,\qquad
         c_k^{4/k}\le C_k^l c_4 .
$$
因此 $c_k\le c_k^{6/k}\le C_k^{2l} c_2 c_4$。对 $v\ge0$ 逐项展开指数，右边乘积正好用两份独立自旋表示，
$$
     \mu e^{v\sum_i\Re z_i^k}
           \le \mathbb E\exp\left(C_k^2 v
                        \sum_i\Re(z_i^2(z'_i)^4)\right).
$$
据 (4) 得 (1)，负 $v$ 作整体转动即可。分配给两份副本的幂无须相同。

## 单层观测的余量

在[只观察一个高频表](noise.md#只观察一个高频表)里，(6) 的十六阶矩上界 $C d^e$ 可另取三十六阶矩，上界为 $C\sqrt d$。事实上给定该页扩充记录 $W$ 的辅助圆周图里，记实预测为 $q_i$、未除的模长为 $\rho_i$，则
$$
   q_i^{36}\le \rho_i^{36}
                   \mathbb E_\sigma[\cos(6\arg D_i)\mid W]
                     \le\mathbb E_\sigma[\Re D_i^6\mid W] .
$$
这里 $D$ 仍表示未观察的一层复坐标。第一式是[整数荷弦矩下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，第二式用 $\rho_i\le1$。用 $b_i=|m_i|^{35}$、$v=\sqrt d$ 重做[未观察层矩估计](noise.md#未观察的一层有十六阶矩)，改用 (1) 的熵变分，即得到所述结论。复用该页 (7) 时将 Hölder 指数改成 $18/17,18$，于是 (2) 的右边还可用
$$
             C\left(d^{3a\gamma}+d^{1-\gamma}
                                     +d^{(1/2+17\gamma\beta_0)/18}\right).
$$
故只须 $\beta_0>33/68=0.485294\ldots$ 即可选择 $\gamma$ 略小于 $2/3$，让三个幂都超过 $1/3$。这里的 $\beta_0$ 是[高频的附加信息 (1)](noise.md#记录和块)或[同一记录的两份样本 (4)](noise.md#无附加记录的估计和同一记录的两份样本)扣去一次幂后的指数。带记录的这个输入仍缺。

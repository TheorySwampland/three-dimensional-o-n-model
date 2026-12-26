# 四次系数与经典涡旋的每荷代价

**研究推导，待复核。** 取[二维经典能量 (1)](classical.md#连续的变分数)，$E_\infty=\inf_{b\ge1}E_b/b$。以下三个区间的分界是经典平方配对的系数。尚未据此定义量子理论在固定非零电荷下的相变线。

## 结论

对 $b\ge1$，
$$
 \boxed{\quad
 \begin{array}{ll}
  0<\kappa<1/8:
    &c_\kappa\sqrt b
      \le E_b-2\pi\sqrt{2\kappa}\, b\le C_\kappa\sqrt b,\\
  \kappa=1/8:
    & E_b=\pi b ,\\
  \kappa>1/8:
    & E_b\ge(\pi+c_\kappa)b .
 \end{array}
 \quad}                                                            \tag{1}
$$
各 $c_\kappa>0$。特别在 $\kappa<1/8$，$E_\infty=2\pi\sqrt{2\kappa}$ 且没有有限荷达到这一斜率。对 $\kappa>1/8$，这里证明 $E_\infty>\pi$，未证 $E_\infty=E_1$。

由[全荷经典主项](vortex.md#结论)，对**每个** $0<\kappa<1/8$ 及相应充分小 $e$，原 GG 连续单极质量违反全正荷凸性，且每单位荷代价的下确界与 $m_1$ 的差至少 $c'_\kappa/e^2$。甚至在趋弱电荷时，有任意大荷严格低于所有非零两簇阈值，详见[末节](#任意高处的严格结合)。这把[小四次系数的容量判据](tube.md#结论)推广到整个严格小于 $1/8$ 的区间。所有这些结论仍可用于先取充分细层的原格率。

## 小于临界系数

写 $s=\sqrt{2\kappa}$，$s<1/2$，$b>0$。固定试探，$B=(dA)_{12}$，$M=1-|z|^2$，$j=\operatorname{Im}(\bar zD_Az)$，$\mathcal T=\int |D_Az|^2$。可把标量投影到单位闭盘。能量不增，且以下微分和分部积分对投影后的局部 Lipschitz 表仍成立。因此 $0\le M\le1$。设超出线性下界的量为 $\mathcal D=\mathcal I-2\pi s b$。用[流的微分恒等式](classical.md#连续的变分数)有
$$
    \mathcal D\ge (1/2-s)\mathcal T
                           +\tfrac12\|B-sM\|_2^2 .                 \tag{2}
$$
事实上 $2\pi b=\int B M-\int2\operatorname{Im}(\overline{D_1z}D_2z)$。再将同一流恒等式乘 $M$ 积分，因 $|dM|\le2|z||D_Az|$、$|j|\le|z||D_Az|$，
$$
       \left|\int M(1-M)B\right|
           \le\left|\int dM\wedge j\right|+\mathcal T
           \le3\mathcal T .
$$
置 $V=\int M^2(1-M)$，则 $sV\le3\mathcal T+\sqrt V\|B-sM\|_2$，由 (2) 得 $V\le C_\kappa\mathcal D$。于是
$$
       \int |d(M^2)|\le4\sqrt{V\mathcal T}\le C_\kappa\mathcal D,
       \qquad \int M^4\le C_\kappa\mathcal D^2 .
$$
第二式只需二维的一阶 $L^1$ Sobolev 界。对紧支 $u=M^2$，在两轴分别用 $|u|\le\int|\partial_i u|$ 的逐线形式，相乘再积分即可。

因为 $1-M^2\le 2(1-M)$，
$$
     \int M^2\le\int M^4+2V\le C_\kappa(\mathcal D+\mathcal D^2).
$$
再用 $2\pi b\le\mathcal T+s\int M^2+\|M\|_2\|B-sM\|_2$，得 $b\le C'_\kappa(\mathcal D+\mathcal D^2)$。整数 $b\ge1$ 给 $\mathcal D\ge c_\kappa\sqrt b$。

对上界取 $R^2=\sqrt{2/\kappa}\,b$。令 $A=b\min\{\rho^2/R^2,1\}\,d\theta$，$z=f(\rho)e^{-ib\theta}$，$f=0$ 于半径 $R$ 内，$R+1$ 外为一，导数有绝对上界。圆盘内磁场 $2b/R^2$，标量为零，故磁场及势能恰给 $2\pi\sqrt{2\kappa}\,b$。过渡环带内角协变导数为零，额外代价至多 $C_\kappa(R+1)$。可在固定 $b$ 下光滑逼近此连续分片光滑势，不改变外部规范。证得首行。

## 临界系数

只须证 $E_1\le\pi$，然后用[次可加性和线性下界](classical.md#连续的变分数)。取 $z=f(\rho)e^{-i\theta}$，$A=a(\rho)d\theta$，解
$$
      f'=(1-a) f/\rho,\qquad a'=\rho(1-f^2)/2,\qquad
         a(0)=0,\qquad \lim_{\rho\downarrow0} f(\rho)/\rho=v>0 .
                                                                    \tag{3}
$$
给出存在性的直接论证。写 $x=\rho^2$、$F=f/\rho$，则
$$
        a(x)=\tfrac14\int_0^x (1-uF(u)^2)\,du,\qquad
        F(x)=v\exp\left(-\tfrac12\int_0^x a(u)/u\,du\right).
$$
在固定 $v$ 邻域的小区间上，右侧是 $F$ 的一致收缩，给连续依赖。由 $a(u)/u=\tfrac14\int_0^1(1-u t F(ut)^2)dt$ 逐层微分得光滑性，故原点也给光滑场。

在 $0<f,a<1$ 内两者严格增加。在有限正半径触及 $f=1$ 或 $a=1$ 的两类初值分别开放，因各自先到时导数严格正，不能同时到达，否则常解的向后唯一性矛盾。小 $v$ 使 $a$ 先到，因此前 $f\le v\rho$，例如取到 $\rho=3$。大 $v$ 使 $f$ 先到，因 $a\le \rho^2/4$ 且 $f\ge v\rho e^{-\rho^2/8}$。所以存在不在这两个开集内的 $v$。对应解全局留在开方块，极限都是一，否则第一或第二方程的积分发散。

在半径 $R$ 内由 (3) 有 $2\operatorname{Im}(\overline{D_1z}D_2z)=-|D_Az|^2$ 和 $B=(1-f^2)/2$。流的周界积分为 $2\pi f(R)^2(a(R)-1)$。故圆盘能量为
$$
                  \pi\big(a(R)+f(R)^2(1-a(R))\big)
                       \longrightarrow\pi .
$$
在 $[R,2R]$ 上以导数 $O(1/R)$ 的平滑截断将 $1-f,1-a$ 同时截至零。新增导数项的能量至多 $C((1-f(R))^2+R^{-2}(1-a(R))^2)$，其余项按原尾能量控制，因 $f$ 已至少为 $1/2$。故可用于 (1) 的变分类，证得临界行。

## 大于临界系数

仍先投影到闭圆盘。记 $D_-=D_1-iD_2$，则 $\|D_-z\|_2^2=\mathcal T+\int2\operatorname{Im}(\overline{D_1z}D_2z)$，有
$$
      \mathcal I-\pi b=\tfrac12\|D_-z\|_2^2+
          \tfrac12\|B-M/2\|_2^2+(\kappa-1/8)\|M\|_2^2 .             \tag{4}
$$
用下面的局部估计得到
$$
         \mathcal T\le C\big(\|D_-z\|_2^2+\|B\|_2^2+\|M\|_2^2\big).
                                                                    \tag{5}
$$
于是 $\mathcal I\le C_\kappa(\mathcal I-\pi b)$，结合 $\mathcal I\ge\pi b$ 得到 (1) 的第三行。

在半径二的圆盘上作轴规范，令 $A_1=0$，$A_2$ 为沿水平直线从中轴积起的 $B$ 原函数。于是 $\|A\|_2\le C\|B\|_2$。因 $|z|\le1$，只需在从此圆盘到同心单位圆盘的限制下证明
$$
         \|\nabla z\|_{2,\rm in}
               \le C\left(\|(\partial_1-i\partial_2)z\|_2
                                        +\|1-|z|\|_2\right).
$$
令 $g=(\partial_1-i\partial_2)z$ 延零到平面。取 $w$ 的 Fourier 变换为 $\hat g/(ip_1+p_2)$。低频 $|p|\le1$ 用 $\|g\|_1\le C\|g\|_2$ 及 $|p|^{-1}$ 局部可积，高频用 Plancherel，得 $\|w\|_{2,\rm out}+\|\nabla w\|_2\le C\|g\|_2$。$h=z-w$ 在圆盘内反全纯。故只需证
$$
           \|\nabla h\|_{2,\rm in}
                            \le C\||h|-1\|_{2,\rm out}.
$$
若右端不含 $C$ 的值至少为一个固定小数，直接用内点导数界及 $\|h\|_{2,\rm out}\le C+\||h|-1\|_{2,\rm out}$。若足够小，半径 $3/2$ 内有 $1/2\le |h|\le2$，否则由一致的内点梯度上界在一枚固定大小的小圆盘内模长偏差有固定正下界。于是 $\log|h|$ 调和，内域的梯度二阶范数只付该函数在半径 $3/2$ 内的二阶范数。用 $|\nabla h|=\sqrt2|h||\nabla\log|h||$ 给出结论。以有界重叠的单位圆盘覆盖平面，平方相加得 (5)。这里未要求全平面有可积的一份联络势。

## 任意高处的严格结合

固定 $0<\kappa<1/8$，写 $\gamma=2\pi\sqrt{2\kappa}$、$D_j=E_j-\gamma|j|$。由首行存在 $c_\kappa,C_\kappa>0$ 使
$$
                    c_\kappa\sqrt{|j|}\le D_j
                           \le C_\kappa\sqrt{|j|}\quad(j\ne0).
$$
给任意正整数 $B$，可在 $[c'_\kappa B,C'_\kappa B]$ 中取一枚正整数 $b$，使
$$
     \inf_{k\ne0,b}(E_k+E_{b-k})-E_b\ge c_\kappa/2 .                \tag{6}
$$
具体从 $B$ 出发，若当前一枚荷不满足 (6)，将它按取到最小和的两份非零荷拆开，允许相反符号。最小和存在是因为 $E_k\ge\gamma |k|$。每次增加总能量至多 $c_\kappa/2$，而 $n$ 份的总能量至少为 $\gamma B+n c_\kappa$。故至多 $2C_\kappa\sqrt B/c_\kappa$ 份后停止，且
$$
        c_\kappa\sum_l\sqrt{|j_l|}
            \le\sum_l E_{j_l}-\gamma B\le 2C_\kappa\sqrt B .
$$
因 $\sum_l |j_l|\ge B$，最大 $|j_l|$ 至少为 $c'_\kappa B$，上界也由此式直接得到。取其绝对值为 $b$ 即可。

对于上述每个固定 $B$ 和所得的 $b$，[全荷主项](vortex.md#结论)及一致线性下界使 (6) 传到量子质量上，
$$
           \tau_b-m_b\ \ge\ c_\kappa/(4e^2)
                          \qquad(0<e< e_*(\kappa,d,B)).            \tag{7}
$$
确实先排除 $|k|$ 超出固定倍数 $B$ 的拆分，再用余下有限项收敛。也可先选任意有限批次的 $B$ 再共用电荷门槛。因此趋弱电荷时可使**严格低于非零荷两簇阈值的不同荷数目任意大**。没有从这个量词推出同一固定 $e$ 处有无穷多种结合荷。

此外对每个固定 $b$，$e^2(m_b/b-\inf_{j\ge1}m_j/j)$ 都趋向严格正的 $D_b/b$，故弱电荷下逼近大荷斜率的任何选荷都须趋于无穷。特别 $m_1>\inf m_j/j$，与全荷凸性矛盾。这里仍缺[从阈下到孤立质量](detector.md#一个正迹条件)的单扇区紧性。

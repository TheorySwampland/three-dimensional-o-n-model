# 立方环面绕数的条件中心极限与局部极限

三维最近邻单位球面，固定有限 $N\ge2$，$L$ 按二次幂趋于无穷，$V=L^3$。逆温度 $\beta$ 在有序集内给定紧区间 $J$。写 $m=m_*(\beta)$、$\rho$ 为体刚度、$A=m^2/\rho$ 为一根横轴的牛顿核系数。研究推导，待复核。

## 结论

固定内空间一个二维平面 $P$，同一符号也表示正交投影，取一根格轴为时间。零场立方环面中给定平面外的全部分量 $z$，半径 $r_i^2=1-|z_i|^2$，平面内是边强 $\beta r_i r_j$ 的零场圆周。记 $W$ 为其 Fourier 整数流的有符号净绕数，$p_q(z)=\Pr(W=q\mid z)$，
$$
      k(z)=L^{-1}\mathbb E[W^2\mid z],\qquad
      D(z)=V^{-1}\sum_i |P s_i|^2 .
$$
$z$ 始终按真实零场边缘取样。用 $\nu$ 表示磁化沿平面内一轴 $X$ 的定向态，$Y$ 为单位横轴，
$$
   a=\nu(X_0^2-Y_0^2),\qquad
   x(z)=\left[\frac2N+\frac{D(z)-2/N}{a}\right]_{[0,1]} .
$$
方括号将数截到所标区间。$a\ge m^4$ 由[同址下界](../../../ising-to-o-n/work/phase-diagram/loop.md)成立。$N=2$ 时 $z$ 为空，$x=1$。令 $e$ 为均匀单位向量，$U=|Pe|^2$。当 $N>2$ 时 $U$ 服从 $\operatorname{Beta}(1,(N-2)/2)$，当 $N=2$ 时 $U=1$。有
$$
 \boxed{\begin{aligned}
      x(z)&\Longrightarrow U,\\
      k(z)-\rho x(z)&\longrightarrow0,
 \end{aligned}}
 \qquad
 \boxed{\quad
        \mathbb E[e^{t W/\sqrt L}\mid z]
                 -e^{\rho t^2 x(z)/2}\longrightarrow0 .
       \quad}                                                       \tag{1}
$$
上式后两个差在任一固定有限阶的 $L^p$ 范数中趋零，右式可在任意复紧集上先取上确界，亦可对 $t$ 作固定阶微分。特别
$$
      L^{-1}\mathbb E W^2\to 2\rho/N,\qquad
      W/\sqrt L\Longrightarrow\sqrt{\rho U}\, Z ,
$$
$Z$ 为与 $U$ 独立的标准实高斯。这里按同一温度写极限，允许温度列收敛到 $J$ 内一点。$N\ge3$ 时最后一个极限一般不是高斯。

还有一致的整数局部极限。置 $g_b(y)=e^{-y^2/(2b)}/\sqrt{2\pi b}$，$b>0$。写
$$
    g_b^{(M)}(y)=\frac1{2\pi}\int_{-M}^M
                                e^{-\mathrm i t y-bt^2/2}\,dt
                           \qquad (b\ge0).
$$
则
$$
 \boxed{\begin{aligned}
   \sup_{q\in\mathbb Z}
       \left|\sqrt L\,\Pr(W=q)
                    -\mathbb E g_{\rho U}(q/\sqrt L)\right|&\to0,\\
   \lim_{M\to\infty}\limsup_{L\to\infty}
      \mathbb E\sup_{q\in\mathbb Z}
       \left|\sqrt L\,p_q(z)
                    - g_{\rho x(z)}^{(M)}(q/\sqrt L)\right|&=0 .
 \end{aligned}}                                                       \tag{2}
$$
第二式保留截断，避免 $x(z)=0$ 时需给高斯密度赋值。去掉截断的相同一致逼近在概率意义下成立，对 $x(z)=0$ 可任意约定。尤其
$$
          \sqrt L\,\Pr(W=0)\to
             \frac{\Gamma(N/2)}{\sqrt{2\rho}\,\Gamma((N-1)/2)} .
                                                                     \tag{3}
$$
与原来[稀荷和大绕数](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/charge.md)的 $|q|\gg\sqrt L$ 一侧相比，这里包含 $q=0$。对圆周也确定了[原子尺度](../../../ising-to-o-n/work/continuity/atom.md)中的常数。

## 用半周期反射从非零频率读出刚度

先在实均匀场 $h e$ 中取 $h=L^{-2-\delta}$，$\delta>0$ 充分小。$e$ 在本节先固定，取 $T$ 使 $Te$ 为一根单位横轴，且 $T$ 只在这两轴内作直角转动。写 $Y_i=(Te)\cdot s_i$，
$$
      j_i=\beta(Ts_i)\cdot s_{i+\mathbf e_1},\qquad
      c_L=\beta\mu_h[(Ts_i)\cdot(Ts_{i+\mathbf e_1})],\qquad
       M_L=\mu_h(e\cdot s_i).
$$
时间方向边的读数放在边中点。对边表或点表 $F$ 记 $\widehat F(k)=V^{-1/2}\sum_i e^{-\mathrm i k\cdot x_i}F_i$，其中 $x_i$ 是边中点或点位置。下文特殊频率 $k=(2\pi n/L,0,0)$，$w=2\sin(\pi n/L)$，$Q=\mu_h|\widehat Y(k)|^2$。$j$ 的均值为零。对任意固定非零整数 $n$，
$$
       M_L\to m,\qquad
       w^2 Q\to A,\qquad h Q\to0.
$$
见[有限尺寸磁化 (5)](finite.md#在有限图直接估谱导数)及[横向谱 (3)](casimir.md#纵向响应的离散主项)。最后两项只用频率沿时间的第一组谐波，并不需要零频的谱近似。

令 $\nabla Y_i=Y_{i+\mathbf e_1}-Y_i$。在非零频率，局部转动的两个 Ward 恒等式给出
$$
 \begin{aligned}
     \mu_h\widehat j(k)\overline{\widehat{\nabla Y}(k)}
                              &=M_L-hQ ,\\
        c_L-\mu_h|\widehat j(k)|^2
                              &=(h M_L-h^2 Q)/w^2 .
 \end{aligned}                                                       \tag{4}
$$
事实上沿 $T$ 转过位置角 $t f_i$，作用的一阶导数是 $\sum_i j_i\nabla f_i-h\sum_iY_i f_i$，这里 $f$ 只依赖时间。对 $Y$ 插入一次分部得第一式，对配分两次微分得第二式。两式亦见[角流的局部转动](../../../ising-to-o-n/work/continuity/crossover.md)。有 $0\le\mu_h|\widehat j|^2\le c_L$，零频也成立。上界来自给定转动平面外的分量后作圆周 Fourier 展开，场可视作角零的外部标签，实角配分比至多为一。所有 $w^2 Q$ 一致有界，由周期非零频位移界。

取残差 $F_i=j_i-(m/A)\nabla Y_i$，其法向反射为奇。以 $S_L(n)=\mu_h|\widehat F(k)|^2$ 表示沿时间的谱，则
$$
        \sup_{L,n} S_L(n)<\infty,\qquad
        S_L(n)=c_L-\rho+o(1)\quad(0\ne n\text{ 固定}).
$$
第二式直接代入 (4)。**把零频放回去**。时间整面反射 $t\mapsto-t$，取边中点在 $(0,L/2)$ 内的全部 $F$ 之和作测试。由奇性和反射正性，它与另一半的和的乘积均值非正。于是
$$
    S_L(0)\le\sum_{n\ne0}
                      |\widehat d_L(n)|^2 S_L(n),\qquad
    d_L(t+1/2)=
           \begin{cases}
             1,&0\le t<L/2,\\
            -1,&L/2\le t<L .
           \end{cases}                                               \tag{5}
$$
这里 $\widehat d_L$ 用 $1/L$ 作一维归一，$-L/2<n\le L/2$。事实上全和的平方减去两半差的平方正好是四倍交叉积。权重和为一，模至多 $C/(1+|n|)$ 的是 $\widehat d_L(n)$。故右端等于 $c_L-\rho+o(1)$。因为零频梯度消失，
$$
           c_L-\mu_h|\widehat j(0)|^2\ge\rho-o(1).
$$

## 回到严格零场

对任意固定转动平面 $P$，令 $K_L(h e;P)$ 为在时间边上统一加角后对数配分的负二阶导数除以 $V$，在零角取值。取含 $e$ 的平面时它就是上节最后一行左侧。对其余基本平面也非负。将 $P$ 的转动生成元在以 $e$ 为首轴的基中展开，各基本平面的混合项由逐根横轴反号消失。含 $e$ 的那些系数平方和为 $|P e|^2$，故
$$
                      K_L(h e;P)\ge \rho |P e|^2-o(1).
$$
现在对 $e$ 均匀平均。平均场态相对于零场态的密度正比于 $\Phi(H\sqrt B)$，$H=hV=L^{1-\delta}$，$B=|\overline s|^2$，$\Phi$ 为单个单位球面坐标的矩母函数。该密度给出的概率与零场的总变差为 $O(L^{-\delta})$。事实上沿 $0\le H'\le H$ 微分概率，导数是中心化的 $f_{H'}(B)=\sqrt B(\log\Phi)'(H'\sqrt B)$ 乘概率。由[模长矩 (1)](round.md#结论)和[方向函数的界](nodal.md#只改变全图平均的模长权)，其一阶绝对矩至多 $C/L$，可先限制 $B$ 离开零，其余部分用固定精度集中。

曲率中的接触项有界，总角流除以 $\sqrt V$ 在两个概率下都有一致的固定阶矩。后一条见[角流指数界](../../../ising-to-o-n/work/continuity/ordered-current.md#空间谱)，也可在给定 $z$ 后把角场选在零角，比较加实角前后的配分比。角取 $t/\sqrt V$，指数减去一次项后逐构形至多差 $C t^2$，故实矩母函数至多 $e^{C t^2}$。这个比较适用于任意方向 $e$。于是总变差比较及流平方的一致可积性给
$$
      \mathbb E k(z)=K_L(0;P)\ \ge\ 2\rho/N-o(1).                 \tag{6}
$$
第一等号因为均匀时间角的 Fourier 乘子为 $e^{\mathrm i\theta LW}$。这里各取向下角流均值为零，可以在平均时使用同一个二次读数。

## 恰好抵消取向代价的二次权

令 $b(z)=(D(z)-2/N)/a$。有
$$
      b(z)\Longrightarrow U-2/N,\qquad
      \mathbb E b(z)=0,\qquad
      x(z)-2/N-b(z)\to0\quad\text{于任意有限阶范数}.
$$
第二式由各向同性。第一式用[经验概率与整盒磁化](../../../ising-to-o-n/work/phase-diagram/loop.md)。具体地，随机经验态的任一极限几乎必然是平移不变 Gibbs 态，磁化长度为 $m$，因而是随机方向 $e$ 的定向态。在此态中 $\nu_e|P s_0|^2=2/N+a(|P e|^2-2/N)$。方向由对称性均匀，给出第一式。最后一式由有界性和截断的连续性。对温度列用[定向态连续性 (2)](../../../ising-to-o-n/work/continuity/thermal-limit.md#一两个上半连续量)。

记 $M_z(t)=\mathbb E(e^{t W/\sqrt L}\mid z)$。由[圆周的电流倍增 (1)、(3)](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)及相位取模，对实 $t$ 有
$$
           \tfrac12 t^2 k(z)\le\log M_z(t)
                \le \beta V(\cosh(t/\sqrt V)-1).
$$
上界只用时间边偏移 $-\mathrm i t/\sqrt V$，逐条取模。下界由 $M_z(2t)\ge M_z(t)^4$ 反复对半然后二阶展开。关键上界为
$$
         \limsup_{L\to\infty}
          \log\mathbb E\left[
             M_z(t)\exp\{-\rho t^2 b(z)/2\}\right]
                   \le \rho t^2/N.                                  \tag{7}
$$
沿收敛温度列右侧取极限值。$N=2$ 时 $b=0$，用[体化学势及倍增](../../../ising-to-o-n/work/continuity/thermal-limit.md#一两个上半连续量)。$N>2$ 时给出系数。置
$$
            R=P-\frac2{N-2}P^\perp,\qquad
            v=-\frac{\rho(N-2)}{2Na},\qquad
            \mu=t/\sqrt V .
$$
则 $v\mu^2\sum_i s_i\cdot R s_i=-\rho t^2 b(z)/2$。所用单点作用只读 $z$，故对含该作用的增压应用[联合倍增](../../../ising-to-o-n/work/continuity/charge-ordered.md#一同时放大角偏移和单点扰动)。将 $|\mu|$ 倍增到 $[s,2s]$，每点增压除以 $\mu^2$ 只会变大。固定 $s$ 先去体积，利用该文的体极限，在正逆温紧集也一致，切边费用一致，体压强对 $\log\beta$ 的凸性也可直接用角流正展开。随后令 $s\downarrow0$，由[任意固定实 $v$ 的同方向上界 (5)](../../../ising-to-o-n/work/continuity/charge-length-limit.md#二正磁化时同时选择方向)有
$$
        \limsup\frac{p(\mu,v\mu^2)-p(0,0)}{\mu^2}
        \le\max_{|e|=1}
            \left\{\frac{\rho}2 |Pe|^2+v a\,e\cdot R e\right\}
        =\rho/N .
$$
上式的体量只在极限温度读取，$v$ 同样取极限值。原文取 $|v|$ 很小是在用上界**选择**平面内方向的下一步，这里让每个方向同值。即得 (7)。

取固定实 $t\ne0$，则 $Y_L=\log M_z(t)-\rho t^2 b(z)/2$ 一致有界，由 (6) 得 $\mathbb E Y_L\ge\rho t^2/N-o(1)$。与 (7) 及 Jensen 合用，知均值收敛到上界且方差趋零。再由
$$
       0\le\log M_z(t)-t^2 k(z)/2,\qquad
       \mathbb E[\log M_z(t)-t^2 k(z)/2]\to0
$$
得到 (1) 的实轴结论。各 $M_z$ 是整函数，在任何复紧集上一致有界。沿任一子列取更细子列令实有理点的差几乎处处趋零，对差用正规族及解析唯一性，再用有界性得所述任意有限阶范数结论。

## 按层磁化的平面投影分环带

令 $p_q=\Pr(W=q)$。时间第 $j$ 层的自旋平均为 $M_j$，其平面投影用复数 $u_j$ 表示。由[整盒集中 (2)](round.md#固定精度的零场集中)及[层平均差 (4)、(5)](../../../ising-to-o-n/work/continuity/atom.md#层间振荡与任意一荷乘算子)的逐分量证明，
$$
   \Pr(|M_0|<m/2)\le C e^{-cL},\qquad
      \mathbb E|u_1-u_0|^2\le C/L^2,\qquad
      \Pr(|u_0|\le r)\le C r^2+C e^{-cL}\quad(0<r\le2).
$$
末式给定 $|M_0|$ 后用方向均匀。$N=2$ 也成立。以下常数对 $J$ 一致。

取一族实连续径向截断 $\psi_r$，其中 $r=1,1/2,1/4,\ldots$，支在 $r/2\le |u|\le 2r$，Lipschitz 常数 $C/r$，且在 $0<|u|\le1$ 时 $\sum_r\psi_r(|u|)^2=1$。例如在 $-\log_2 |u|$ 的每个整区间上用四分之一周期的余弦和正弦在相邻两个指标间过渡。取
$$
               F_r(u)=\psi_r(|u|)u/|u|,\qquad F_r(0)=0.
$$
记 $b_{q,r}$ 为把 $|F_r(u_0)|^2$ 的层乘法算子插在 $q$ 荷的周期迹内、除以全迹。则 $\sum_r b_{q,r}=p_q$，$\sum_q b_{q,r}=\mu_0 |F_r(u_0)|^2$。单点恰抵消的零测集对层先验也为零。转移算子正，对平面转动对易，并按整数荷分解。[荷一乘法的矩阵元证明 (6)](../../../ising-to-o-n/work/continuity/atom.md#层间振荡与任意一荷乘算子)逐字适用，给出
$$
    \sum_q(\sqrt{b_{q+1,r}}-\sqrt{b_{q,r}})^2
           \le CL\,\mathbb E|F_r(u_1)-F_r(u_0)|^2 .
$$
对 $r\ge1/L$，右端至多 $C/L$。事实上 $F_r$ 是 $C/r$-Lipschitz，且差非零要求至少一层满足 $|u_j|\le2r$。给定 $M_0,M_1$ 后再整体均匀转动，在 $|M_j|\ge m/2$ 时该条件概率至多 $C r^2$，而 $|u_1-u_0|^2\le |M_1-M_0|^2$，后者均值同样是 $O(1/L^2)$。其余情形花费指数小量。因此
$$
       \sup_q b_{q,r}
        \le \sum_q |b_{q+1,r}-b_{q,r}|
        \le C r/\sqrt L,\qquad
       \sqrt L\,|b_{q,r}-b_{q',r}|
        \le C \sqrt r\, (|q-q'|/\sqrt L)^{1/2}.
$$
第一式用 $\sum_q b_{q,r}\le C r^2$ 与 Cauchy，第二式先比较平方根。剩余 $r<1/L$ 的总概率至多 $C/L^2$。按二次幂可和，得到 $\sqrt L\,p_q$ 的一致有界性和以 $q/\sqrt L$ 为自变量的渐近等度连续性。由 (1) 的弱收敛和极限密度的连续性，(2) 第一式在紧集成立。这里 $\mathbb E U^{-1/2}<\infty$，故密度连续且在无穷远趋零。由紧性和同一等度连续性，结论扩至全轴。取 $q=0$ 并积分 Beta 密度即得 (3)。

## 平面外全部记录下的局部极限

条件特征函数 $M_z(\mathrm i t)$ 是实角配分比，故非负。按 Fourier 反演，把 $[-\pi\sqrt L,\pi\sqrt L]$ 分成 $[-M,M]$ 与两侧。中段替换为 $e^{-\rho t^2 x(z)/2}$ 的误差按 (1) 在一阶范数趋零，对 $q$ 一致。两侧的上确界至多为其在 $q=0$ 的积分。后者的期望由 (3) 减去中段得到，上极限等于
$$
         \mathbb E[g_{\rho U}(0)-g_{\rho U}^{(M)}(0)] .
$$
当 $M\to\infty$ 它趋零，证明 (2) 第二式。因 $U$ 无零处原子，在 $x(z)\ge d$ 先去截断，再令 $d\downarrow0$ 即得概率版本。

# 精确压强若在末端失效时的一张有界双层图

**研究推导，待复核。** 取[次临界压强](pressure.md#记号和结论)的全部条件，固定有限 $N\ge3$，三维最近邻零场单位球面，偶周期磁化率端点的偶周期热力学极限，W、可积二荷纪录和所取的磁根共同子列。以下用
$$
      Z_R(q)=\mathbb E e^{U+q B},\qquad
      U=M\cdot M',\qquad B=W_I-U,\qquad
      W_I=\sum_iY_i\cdot Y'_i .
$$
写 $\mathbb Q_q$ 为按该权归一的律。$q\in[0,1]$ 时，两层间的作用矩阵 $vv^{\mathsf T}+q(I-vv^{\mathsf T})$ 逐项非负且半正定。这一页不预设 $\eta^N Z_R(1)$ 有界。

## 结论

若 $\eta^N Z_R(1)\to\mathcal I(0)D(1)^N$ 失效，沿进一步子列对每个充分小的固定 $\delta>0$ 都可取 $q_R\uparrow1$（可再取子列），满足
$$
               Z_R(q_R)/Z_R(0)=(1+\delta)D(1)^N .
$$
在这张真实双层铁磁图上，记
$$
    V=\eta M,\qquad V'=\eta M',\qquad
       T=\tau\sum_iY_i {Y'_i}^{\mathsf T},\qquad
       A_{ij}=\mathbb E_{\mathbb Q_{q_R}} Y_i^1Y_j^1 .
$$
则有 $c>0$ 使
$$
    \boxed{\quad
       \tau\|A\|_{\rm F}\lesssim1,\qquad
       \mathbb E_{\mathbb Q_{q_R}}
        \exp\{c(|V|^2+|V'|^2+\|T\|_{\rm F})\}\lesssim1 .
          \quad}                                                     \tag{1}
$$
因此 $\eta^N Z_R(q_R)$ 在两个参数即主模系数和余模系数都可再动 $c'\tau$ 的邻域中有一致上界。

取矩阵与向量共同子列，按 $(\eta/D(1))^N$ 乘未归一权。每个极限均有
$$
 \boxed{\qquad
    \mu(dV,dV',dT)=\mu_*+\rho,\quad
    \rho\ge0,\quad \rho(1)=\delta\,\mathcal I(0),
       \qquad V=V',\quad T=T^{\mathsf T}\succeq VV^{\mathsf T} .
      \qquad}                                                       \tag{2}
$$
主项 $\mu_*$ 是 $(2\pi)^{-N/2}\mathcal L(u)^2du$ 在 $(u,u,uu^{\mathsf T})$ 下的像。这就把任意分量下甚至可能无界的末端压强，归约到一张有统一小指数矩的图。与[低分量的压力判据](../continuation/planes/pressure.md#只需余迹在极点尺度下消失)有两处差别。这里 $q_R$ 可比一少得多于 $\tau$，也没有把 $\rho$ 排除在 $T=VV^{\mathsf T}$ 部分之外。

## 先取压强的一个水平

$Z_R(q)$ 对 $q\ge0$ 有非负系数。对每个 $m$，在 $\mathbb E B^m e^U$ 中展开 $e^U$，并在空间上取 $v^\perp$ 的一组正交基，每一项是相同两层磁矩的平方再乘非负系数。由[次临界公式 (1)](pressure.md#记号和结论)，任意固定 $q<1$ 有
$$
        \eta^N Z_R(q)\to\mathcal I(0)D(q)^N .
$$
令 $q\uparrow1$ 得末端下界。因此若等式失效，就有一列严格超过右侧的压强。依连续性在这列上取结论中的水平，$q_R\to1$。

按 $\mathbb Q_0$，$(V,V',B,T)$ 联合趋于
$$
      \left(u,u,\ \mathcal R,\ uu^{\mathsf T}\right),\qquad
      \mathcal R=\sum_{j\ge2}\ell_j G_{1j}\cdot G_{2j} ,
$$
其中 $u$ 按归一的主项分布，与标准高斯余模式独立。确实在[主模的线性化](pressure.md#只在线性化主模时通过临界值)中取 $q=s=0$，每个固定辅助磁源上用该页 (3)，余模式不影响差模式的权。所有有界连续测试可传递。若独立抽两张 $\mathbb Q_0$ 图，标号分别为 $(1,2)$ 和 $(3,4)$，则另有
$$
                  H=\tau\sum_iY_{1,i}^1Y_{3,i}^1
                       \quad\text{紧}.
$$
同样先给定两份辅助源，方向可以不同，各中心化重叠的二阶矩由 (2) 的矩阵比较或[中心化重叠 (2)](center.md#同一图或两份独立图上的重叠)控制，主模读数在所用定标下紧。先限辅助源于紧集，再用高斯积分的尾界取限。

因 $\mathbb E e^{\mathcal R}=D(1)^N$，对任意固定大 $L$ 有
$$
     \liminf_R \mathbb Q_{q_R}(B\le L)
          \ge \frac{\mathbb E[e^{\mathcal R}\mathbf1_{\{\mathcal R<L\}}]}
                     {(1+\delta)D(1)^N} .
$$
故对每个固定 $\delta$ 可取 $L$ 使左边至少 $1-2\delta$。在 $B\le L$ 部分，$\mathbb Q_{q_R}$ 相对 $\mathbb Q_0$ 的密度有固定上界。对两组独立试验取交集同理。

## 小的例外概率给全图的指数矩

先在两组独立的 $\mathbb Q_{q_R}$ 图上考察 $H$。记 $a_R=\tau\|A\|_{\rm F}$。两组独立给 $\mathbb E H^2=a_R^2$，由[中心化重叠 (2)](center.md#同一图或两份独立图上的重叠)有 $\mathbb E H^4\le C a_R^4$。这里取各组的第一层，单图本身已是有竖边的零场模型。于是
$$
                      \Pr(|H|\ge a_R/2)\ge c_1>0 .
$$
此为二次均值和四次均值的直接比较。至少一图在上节的有界密度部分以外的概率上极限至多 $4\delta$。在两图均在该部分时，$H$ 紧。选择 $4\delta<c_1$，得到 $a_R$ 有界。

再记 $C_{ij}=\mathbb E_{\mathbb Q_{q_R}} Y_i^1 {Y'_j}^1$，$C$ 对称且逐项非负，$A\pm C\succeq0$。由两半正定矩阵的乘积有非负迹，$\|C\|_{\rm F}\le\|A\|_{\rm F}$。令 $b_R'=\tau\operatorname{tr} C$，则
$$
             \mathbb E_{\mathbb Q_{q_R}} \tau W_I=N b_R',\qquad
             \|\tau W_I\|_2\le C_N(a_R+b_R')
$$
由[同图重叠 (2)](center.md#同一图或两份独立图上的重叠)取两个点表为该图的两层。若 $b_R'\to\infty$，用一次矩和二次矩作 Cauchy 比较，$\Pr(\tau W_I>N b_R'/2)\ge c_2>0$ 最终成立。在有界密度部分，$\tau W_I=\operatorname{tr}T$ 紧。故令 $2\delta<c_2$，得 $b_R'$ 也有界。

由 (2) 的同图估计再用一次，$\tau W_I$ 有一致小指数矩。$V,V'$ 的各坐标亦有一致次高斯界，因 $v^{\mathsf T}A v\le\|A\|_{\rm F}$，使用非负磁窗的单轴 Lee–Yang 界。最后对任意实矩阵 $J$，$\|J\|_{\rm op}\le c$，两层耦合在插入 $e^{\langle J,T\rangle}$ 后分成两个空间投影，内部矩阵分别为
$$
                     I_N+\tau J,\qquad q_R I_N+\tau J.
$$
以空间投影 $vv^{\mathsf T}$ 和 $I-vv^{\mathsf T}$ 分别展开，固定两种空间槽的个数。每项是同一矩张量与其内部矩阵张量积作用后的内积。故可把对应内部矩阵换成其算子范数乘恒等作为上界。于是该指数的期望至多 $\mathbb E_{\mathbb Q_{q_R}}e^{c\tau W_I}$。逐元素取正负号并缩小 $c$，给出 (1) 及参数邻域的断言。

## 联合极限

将 $e^{q_R B}$ 截在固定高度，利用上节之前的 $\mathbb Q_0$ 联合极限，通过有界非负测试，最后送截断高度至无穷，即得 $\mu\ge\mu_*$。总质量差由所选压强水平给出。

为证 $V=V'$，令 $J_0=vv^{\mathsf T}+q_R(I-vv^{\mathsf T})$。在两层带权律外加独立标准高斯向量 $G$，报告 $H'=J_0^{1/2}(Y+Y')+G$。给定报告后两层独立同律，因高斯密度中的双层项恰好抵消耦合。投到 $v$ 上得
$$
        0\le
        \mathbb E[(H'_v/2-M)\cdot(H'_v/2-M')]
               =\tfrac14(N-\mathbb E|M-M'|^2).
$$
故 $V-V'\to0$ 于二次均值。

每个固定正交矩阵 $O$ 旋转第二层不改变原配分，故在所取的带权律下有
$$
   \mathbb E\exp\left\{
      \tau^{-1}\langle O-I_N,\ q_R T+(1-q_R)V{V'}^{\mathsf T}\rangle
                    \right\}=1 .
$$
因 $q_R\to1$，在极限中 $\langle O-I_N,T\rangle\le0$ 几乎处处成立。取可数稠密集再连续延拓，先取一参数转动在零处微分，再取坐标反射，得 $T=T^{\mathsf T}\succeq0$。最后对任意单位向量 $e$，插入
$$
        \exp\left[-\tau^{-1}q_R\,
                    e^{\mathsf T}(T-V{V'}^{\mathsf T})e\right]
$$
只是将非主空间槽的内部矩阵改为 $q_R(I_N-ee^{\mathsf T})$。同一矩张量比较给期望不超过一。因此在极限中残差也半正定，这证明 (2)。

本页保留了带小指数矩的极点测试，而没有依靠多分量标签表的平方一致可积性。仍须消去 (2) 中的额外质量，特别是仅在非主空间次数发散而乘 $\tau$ 后趋零时出现的质量。

# 用全图时钟优先读取净数大的边

研究推导，待复核。续[全部桥半径和局部箭头](holonomy.md)及[随机删边](../secondaxis/thinning.md)。允许在读完整张时钟表后优先选择角时间短的边，再读入选边的两向全部次数。条件于物理净流，净数绝对值为 $n$ 的键，以 $1-\exp[-\Theta(\delta)(1+n)]$ 的概率入选。虽然入选率没有统一的小上界，对绕孔读数仍然只付 $O(\delta)$ 的温差。另给出时钟条件下相位配分比的大于一次的矩上界。

## 结论

在有限图上取 $a\le J_e\le B$，其中 $a>0$。取一份普通真空有向 Taylor 流和与之联合的全部桥时钟 $u$，如[完整半径记录](holonomy.md#完整半径)。净流为 $I$，对任意实相位表 $A$ 写
$$
         X=\exp(\mathrm i A\cdot I),\qquad
         D_J=\mathbb E X=Z_J(A)/Z_J(0),\qquad D_u=\mathbb E[X\mid u].
$$
对充分小的 $\delta>0$，存在取值于 $[0,1]$ 的不减函数 $q_e(u_e)$，只用到本边的强度和 $\delta$。给定全部时钟后，以此概率逐键独立选择 $T$。记录 $\mathcal R$ 包含**全部时钟**、$T$ 及 $T$ 上两向所有次数。则
$$
 \boxed{\begin{aligned}
       \Pr(e\in T\mid I)&=1-\exp[-\lambda_e(I_e)],\qquad
           c\delta(1+|I_e|)\le\lambda_e(I_e)\le C\delta(1+|I_e|),\\
       \Pr(e\in T\mid (u_f,\mathbf1_{f\in T})_{f\ne e})&\le C\delta,\\
       \mathbb E|\mathbb E[X\mid\mathcal R]|^m
          &\le D_{J-C_1\delta}^m
                                  \qquad(1\le m\le1+c_1\delta).
 \end{aligned}}                                                     \tag{1}
$$
常数只依赖 $a,B$，$J-C_1\delta$ 表示所有键同时减去同一数。条件于 $I$ 时各入选位也相互独立。所有时钟可换为所有桥的完整半径路径。

在[厚方环](../secondaxis/annulus.md#结论和输入)中，$X=(-1)^W$ 取绕孔奇偶，固定 $\beta>\beta_\chi$。若 $\delta$ 充分小，则 (1) 在该文的正下密度尺度上给出
$$
          \inf_{\widehat X(\mathcal R)}
                      \Pr(\widehat X\ne X)\ge c_\beta>0 .             \tag{2}
$$
确实最小误判概率是 $(1-\mathbb E|\mathbb E[X\mid\mathcal R]|)/2$，只须 $\beta-C_1\delta\ge\beta_\chi$。若 $0<\gamma<\kappa$，其中 $\kappa$ 取[厚方环上界 (5)](holonomy.md#厚方环的典型切口)，并取 $\delta=r^{-1+\gamma}$，则对几乎每个 $\beta\in(0,\beta_c)$，
$$
            \mathbb E|\mathbb E[X\mid\mathcal R]-D_u|
                                                      =o(D_\beta)   \tag{3}
$$
沿二进 $r$ 成立。这只比较加读方向和只看全图时钟。没有把单独的 $D_u$ 替换为常数。

## 单边先验的公共部分

写 $\rho_J$ 为[单边时钟先验](../xy/clockpower.md#角时间的单边先验)，此节 $J$ 为一个数。取 $J'=J-\delta\ge a/2$。有
$$
       R(u)=\frac{d\rho_{J'}}{d\rho_J}(u)\ \text{不增},\qquad
       \operatorname*{ess\,sup}R=
          \frac{b(J')}{b(J)}\le e^{C\delta},\qquad
       b(J)=-\left.\partial_\nu\frac{I_\nu(J)}{I_0(J)}\right|_{\nu=0}.
                                                                    \tag{4}
$$
单调性及任意实次矩 $\int u^{\nu^2}\,d\rho_J=I_\nu(J)/I_0(J)$ 来自所引先验的一维扩散证明。由 Bessel 级数 $b$ 在 $J>0$ 上实解析且 $J\downarrow0$ 时 $b(J)=\log(2/J)+O(1)$。单调似然比和实次矩给 $b$ 非负且不增，若在有限处为零便在其后恒零，与解析性矛盾。故 $b$ 在所用紧区间有正下界。以 $1-u^{\nu^2}$ 给 $\rho_J$ 改权再归一，$\nu\downarrow0$ 时质量集中到 $u=0$ 附近，因为总量为 $\nu b(J)+o(\nu)$，而固定 $u\ge\epsilon$ 的部分为 $O_\epsilon(\nu^2)$。$R$ 在此概率下的均值趋于 $b(J')/b(J)$，按不增性也趋于其本质上确界。这证明 (4)。

取 $C_0\ge2$ 大于 (4) 最后不等式的常数，令
$$
       q_e(u)=1-e^{-C_0\delta}R(u)
                    \qquad(J=J_e).
$$
给定本边净数绝对值 $n$ 时，先验要乘 $u^{n^2}$ 再归一，所以
$$
       \Pr(e\notin T\mid I)
              = e^{-C_0\delta}
                       \frac{I_n(J')/I_0(J')}{I_n(J)/I_0(J)}.
$$
$ \partial_J\log(I_n/I_0)=n/J+I_{n+1}/I_n-I_1/I_0$，后两项之差在 $[-1,1]$ 内，故得 (1) 首行。给定其余全部时钟后，本边密度至多为 $\rho_J$ 乘 $D_*(u)=\sum_{n\in\mathbb Z}u^{n^2}$，见[一步读出 (5)](../xy/clockpower.md#一步读出)。因而入选率至多
$$
          \int q_e D_*\,d\rho_J
                    =\frac{e^J}{I_0(J)}-
                         e^{-C_0\delta}\frac{e^{J'}}{I_0(J')}
                    \le C\delta .
$$
给定其它时钟后，其它选择位只另用独立硬币。这证明 (1) 第二行，特别 $T$ 可耦合为独立密度 $C\delta$ 删边集的子集。

## 相位比的时钟矩

对普通时钟律 $P_J$ 及任一固定 $1<m_0<\infty$，有
$$
 \boxed{\qquad
       \left(\mathbb E_{P_J}D_u^m\right)^{1/m}
              \le D_{J-\delta},\quad
           1\le m\le m_0,\qquad m-1\le c_{a,B,m_0}\delta .
         \qquad}                                                    \tag{5}
$$
这里也允许任意预先删图，只对剩余键施加温差。给出与[有源时钟矩](../xy/clockpower.md#沿普通温度积分)方向相反的证明。$D_u$ 随每个时钟坐标 $u_e$ 不增，见[相位平方](holonomy.md#完整半径)。令 $g=D_u^m$。按任意确定次序逐边读取，给定过去后的本边律记为 $\mu$，写
$$
                  \psi(v)=\frac{\mathbb E[g\mid\text{过去},u_e=v]}
                                       {\mathbb E[g\mid\text{过去}]} .
$$
由格条件和单调性，$\psi$ 不增。且 $\psi\le C$，常数只依赖 $a,B,m_0$。确实把 $v$ 置零得到最大条件均值。对 $0<v<v_*$ 取固定足够小的 $v_*$，本边热核在全角上介于 $1/2,2$ 之间。故给定其余时钟时的普通配分与删图可比，两种相位配分比 $D_u,D_{u,e=0}$ 也可比。对未读的其它时钟积分后，该条件均值在 $0<v<v_*$ 仍至少为零处的固定倍数，而 $\mu\ge e^{-B}\rho_{J_e}$ 给这段统一正质量。最后取 $\mu\psi=1$ 即得所述上界。

取 $R=d\rho_{J_e-\epsilon}/d\rho_{J_e}$，$0<\epsilon\ll1$。两者同为递减函数，按[单步熵比较 (6)](../xy/clockpower.md#一步读出)有
$$
      \int \psi\log\psi\,d\mu
                 \le C\int|\psi-1|\,d\mu
                 \le C\epsilon^{-1}\operatorname{Cov}_\mu(\psi,R).
$$
为核对反向，只须把该证明的上集换成下集。两个独立 $\mu$ 样本的 $R$ 之差绝对一阶矩至少为 $c\epsilon$，由 $\mu\ge c\rho_{J_e}$ 及 $u$ 的先验均值 $I_1(J_e)/I_0(J_e)$ 的严格正导数得到。任意分位截断后两侧 $R$ 均值之差至少是该绝对一阶矩的一半，逐层相加即可。

乘回过去的条件均值后取平均，两项条件均值都是过去记录的递减函数，由正关联可将条件协方差的平均放大到无条件。用熵链式法则和[逐边先验的一阶替换](../xy/clockpower.md#沿普通温度积分)，得
$$
      \operatorname{Ent}_{P_J}g\le
         C\liminf_{\epsilon\downarrow0}
            \epsilon^{-1}\big(\mathbb E_{P_{J-\epsilon}}g
                                       -\mathbb E_{P_J}g\big).
$$
单边一次替换的分母是 $\mathbb E_{P_J}R(u_e)=1+O(\epsilon)$，在固定图上余项 $O_{\rm 图}(\epsilon^2)$ 由加权全变差界同样得到。于是 $F(t,m)=m^{-1}\log\mathbb E_{P_{J-t}}D_u^m$ 满足 $\partial_m F\le C\partial_t F$ 几乎处处。沿 $t$ 从零到 $\delta$、$m$ 线性降至一积分即证 (5)。有限图上局部 Lipschitz 及用平行线逼近给定线段的理由与所引证明相同。

## 给定入选表

令 $D_{u,-T}$ 表在已给时钟下再删掉 $T$ 的相位比。给定 $T$ 后，时钟律相对独立先验的密度仍正比于 $Z_u(0)$，但未入选边的先验已换成 $\rho_{J_e-\delta}$，入选边的先验正比于 $q_e\,d\rho_{J_e}$。因 $D_{u,-T}^m$ 随剩余时钟递减，按[全图和删图的时钟比较 (7)](holonomy.md#先给全图半径再读方向)，
$$
     \mathbb E[D_{u,-T}^m\mid T]
           \le\mathbb E_{P_{J-\delta,-T}}D_{u,-T}^m
           \le D_{J-2\delta,-T}^m .
$$
第一步只需固定入选边时钟，再用格条件将它们降到零。第二步是 (5)。由于删边只会增大相位比，先使用 $T$ 的独立上支配，再用[独立随机删图 (1)](../secondaxis/thinning.md#给定有向表)，可得
$$
       \mathbb E D_{u,-T}^m
             \le D_{(J-2\delta)(1-C\delta)^{C_m}}^m
             \le D_{J-C_1\delta}^m .
$$
所用 $m$ 至多取二，常数可统一。最后，给定 $\mathcal R$ 后 $T$ 外是有指定散度的整数高斯流，其相位特征模至多 $D_{u,-T}$，证明了 (1) 末行。

在 $X=\pm1$ 时，仿照 (7) 先给 $u,T$，有
$$
       \mathbb E|\mathbb E[X\mid\mathcal R]-D_u|
                    \le 2(\mathbb E D_{u,-T}-D_J)
                    \le 2(D_{J-C_1\delta}-D_J).
$$
因 $T$ 只依赖时钟和独立硬币，给出 $u,T$ 后 $X$ 的条件均值仍为 $D_u$。利用[厚环温度平移积分](../secondaxis/thinning.md#厚环中超过面积阶的读数)，沿二进尺度在几乎每个所取温度有 $H_\beta-H_{\beta-C_1\delta}=o(1)$，得到 (3)。

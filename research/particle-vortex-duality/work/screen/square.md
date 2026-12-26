# 实角背景中真二荷由普通磁场局部决定

**条件定理，研究推导待复核。** 在[有角背景的联合场律](field.md)中，记一荷场为 $Z$，二荷场为 $Y$，以实 $A,h$ 的角概率取期望 $E_{A,h}$。磁场的零背景维数为 $\Delta,D=D_2$，$\alpha=D-2\Delta>0$。取[真二荷点裂](../../../ising-to-o-n/work/xy-cft/pole/harmonic.md#结论)的常数 $c_2$。对任意非负光滑紧支概率密度 $\varphi$ 和光滑紧支测试 $f$，置
$$
 \begin{aligned}
 c_\varphi &= \sqrt{c_2}\iint \varphi(u)\varphi(v)|u-v|^\alpha\,du\,dv,\\
 P_\epsilon(f)&=
       \frac{\epsilon^{-\alpha}}{c_\varphi}
       \int f(x)\, Z(\varphi_{x,\epsilon})^2\,dx,\qquad
        \varphi_{x,\epsilon}(z)=\epsilon^{-3}\varphi((z-x)/\epsilon).
 \end{aligned}
$$
则有某个 $\eta>0$ 使
$$
                 E_{A,h}|P_\epsilon(f)-Y(f)|^2
                                      =O_f(\epsilon^\eta).           \tag{1}
$$
特别，对任一开集，$Z$ 和 $(Z,Y)$ 在其中给出的完备局部概率代数相同。相对零背景的[欧氏平方](../../../ising-to-o-n/work/xy-cft/integrated.md#从磁场测出二荷)，这里允许曲率非零的实角背景压住点裂位置，不预设两份磁场律彼此绝对连续。

## 外部扭转下的壳预测

先取 $h=0$。在格距 $1/N$ 的零场自由态，令 $Z_N=z/u_1(N)$，$Y_N=z^2/u_2(N)$，各点取最近格点。定义
$$
 \begin{aligned}
   P_{\epsilon,N}(x;u,v)&=\epsilon^{-\alpha}
                          Z_N(x+\epsilon u)Z_N(x+\epsilon v),\\
   D_{\epsilon,N}(x;u,v)&=P_{\epsilon,N}(x;u,v)
                           -\sqrt{c_2}\,|u-v|^\alpha Y_N(x).
 \end{aligned}
$$
给定 $u,v$ 在有界集内，先取 $u\ne v$。对以 $x$ 为中心、格步半径 $l$ 的盒，以 $m_l$ 表在自由四倍盒中给定该盒边界的条件预测的一阶绝对矩。对 $0<\epsilon\le c\delta<1$ 有
$$
 \begin{aligned}
 \limsup_N m_{[\delta N]}(P_{\epsilon,N})
                 +\limsup_N m_{[\delta N]}(Y_N)&\le C\delta^{-D},\\
 \limsup_N m_{[\delta N]}(D_{\epsilon,N})
                       &\le C\delta^{-D}(\epsilon/\delta)^\sigma
 \end{aligned}                                                       \tag{2}
$$
其中 $\sigma>0$，常数可对所有 $u\ne v$ 一致。

确实取 $r=[C_0\epsilon N]$ 使两腿都在 $Q_{r/4}$ 内。给定 $Q_r$ 的边界后用[全对齐比较 (3)](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)，同号两腿各付同一全正边界的一荷费用，因为按[正场实际配偶](../../../ising-to-o-n/work/xy-cft/crown.md#正场中的实际配对)同号腿必须分别接场。真实二荷按同页的二荷界。故两项的 $m_r$ 上极限至多 $C\epsilon^{-D}$，不要求两腿间距有统一下界。

在距中心 $l$ 的坐标镜面上，$2r\le l\le[\delta N]$。令 $b=l/N$。先固定 $\epsilon,\delta$，由纯磁分离收敛及球到半空间的[径向收缩](../../../ising-to-o-n/work/xy-cft/stress/radial.md#两个任意径向态的分离配对)，前两项的反射范数上极限至多 $C b^{-D}$，差的至多 $C b^{-D}(\epsilon/b)^\sigma$。具体地，在半径 $b/2$ 的球中，归一双腿为固定位置对的径向向量乘 $(2\epsilon/b)^{D_{\rm rad}-D}$ 及共同尺度因子，此处 $D_{\rm rad}$ 是径向能量，固定位置对可先按 $C_0$ 缩小。最低投影由真二荷点裂给定，其上有[有限带秩](../../../ising-to-o-n/work/xy-cft/stress/volume.md)给出的正间隙 $\sigma$。固定位置对的径向范数对有界形状一致，因同号两枚磁腿在反射平方的 Wick 上盖中只能配到对侧。故允许 $u,v$ 任意接近。取极限时每个 $u\ne v$ 固定，变动的镜距可再取子列。取[单镜到整盒 (11)](../../../ising-to-o-n/work/xy-cft/screen/crossbox.md#任意幂的传递)中的幂大于 $D+\sigma$，即得 (2)。

在有限个中心各放 $P_{\epsilon,N}$、$Y_N$ 或其共轭，任一端也可放 $D_{\epsilon,N}$。中心间隔大于 $40\delta$。若实扭转窗 $B$ 避开各中心的 $10\delta$ 邻域，则
$$
        \left|[\prod_i W_{i,N}; e^{iX_N(B)}]\right|
                             \le C\prod_i m_{[\delta N]}(W_{i,N}).    \tag{3}
$$
事实上转回角变量，扭转乘子是正的
$$
          \exp\left\{\beta_\chi\sum_e
           [\cos(\nabla_e\theta+\textstyle\int_e B)-\cos\nabla_e\theta]\right\}.
$$
各内端先用给定壳的预测，再对这些预测和外部乘子同时用[固定比例删边比较](../../../ising-to-o-n/work/xy-cft/stress/volume.md#一张切口的代价)，切出各个四倍自由盒。外部乘子在删边图上的期望至多一，因为它是该图真空净流的实相位特征函数。常数与实扭转的幅值无关。这里 (3) 只在充分细格距使用。

## 撤去对角背景的限制

固定两个中心 $x,y$，$|x-y|_\infty>40\delta$。取任一端为 $P_{\epsilon,N}$ 或 $Y_N$，另一端为同类表的共轭。写 $W$ 为它们之积。对实 $A$，以 $B$ 表在两中心半径 $10\delta$ 内撤去 $A$，在 $12\delta$ 外保持不变的光滑截断。若每个点裂中 $|u-v|\ge\epsilon^\kappa$，其中 $\kappa>0$ 固定，则对任意大偶数 $p$ 有
$$
 \limsup_N
   \big|[W; e^{iX_N(A)}-e^{iX_N(B)}]\big|
        \le C_p\,\delta^{1-C/p}\epsilon^{-C_\kappa/p}.               \tag{4}
$$
确实，净流测度非负，$W$ 在这里是单个角色乘正系数。总质量上极限至多 $C\delta^{-2D}$，由 (2)–(3) 取 $B=0$ 即得。相位差用 $|X_N(A-B)|$ 上盖，后者是两枚尺度 $\delta N$ 的有界形状试验各乘 $O_A(\delta)$。用[逐荷矩界 (2)](../current/exponential.md#结论)，$p$ 次矩上极限至多 $C_p\delta^p\epsilon^{-C_\kappa}$，因为共有不超过四枚标签，最小物理间隔至少为 $\min(\epsilon^{1+\kappa},\delta)$，正则变化只付固定负幂。用 Hölder 得 (4)。

令 $\delta=\epsilon^\lambda$，$0<\lambda<\sigma/(2D+\sigma)$。在 (3) 中换成 $D_{\epsilon,N}$ 的一端，按 (2) 付出
$$
                   C\delta^{-2D}(\epsilon/\delta)^\sigma .
$$
先固定 $\lambda,\kappa$ 再取 $p$ 充分大，此项和 (4) 都是 $\epsilon$ 的正幂。因此在 $|x-y|_\infty>40\delta$ 的二点读数中，可把每个点裂换成相应的真二荷并只损失一个正幂。去掉形状限制时，坏形状在 $\varphi(u)\varphi(v)$ 下的质量至多 $C\epsilon^{3\kappa}$，用零角总质量上盖 $C\delta^{-2D}$ 即可，预取 $\kappa=1$ 就够。分母在实角下有[统一正下界](ratio.md#分母及互离核)，故上述误差也适用于角概率。

## 二阶误差与磁源

余下 $|x-y|_\infty\le40\delta$ 的积分可按[无场的两团估计 (3)](../../../ising-to-o-n/work/xy-cft/integrated.md#从磁场测出二荷)进行。实角下每个磁角色的期望模仍由零角值控制。在两团距离 $\ge C_0'\epsilon$ 时，(2)–(3) 也直接给 $C|x-y|^{-2D}$。距离更小时，两个涂抹平方或一个涂抹平方对一个真二荷的积分核模至多 $C\epsilon^{-2D}$，如所引证明。两个真二荷直接用 $|x-y|^{-2D}$。故整个近区为 $O_f(\delta^{3-2D})$。因 $D<3/2$，这证明 (1) 在 $h=0$ 成立。

最后记 $D_\epsilon=P_\epsilon(f)-Y(f)$。由实角上盖和零角磁矩，$\|D_\epsilon\|_{4,A,0}\le C_f\epsilon^{-D}$。真实磁源的密度 $L$ 相对 $E_{A,0}$ 有任意固定的正矩，见[体源指数界](field.md#真实的磁场概率)。用
$$
 E_{A,0}|D_\epsilon|^2 L
      \le (E_{A,0}|D_\epsilon|^2)^{1-1/p}
            (E_{A,0}|D_\epsilon|^4)^{1/(2p)}
            (E_{A,0}L^{2p})^{1/(2p)}
$$
并取 $p$ 充分大即可。以可数稠密测试逐个选几乎处处收敛的子列，$P_\epsilon(f)$ 只读 $\operatorname{supp} f$ 的 $O(\epsilon)$ 邻域，故有开头的局部结论。

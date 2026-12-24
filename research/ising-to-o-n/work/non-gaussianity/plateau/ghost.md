# 旋转一个实磁场时的两枚外点

**研究推导，待复核。** 有限图上可以让一枚实磁场从 $Y$ 轴转向 $X$ 轴。给每色各加一枚固定正号的外点。按旋转本身的分部式，存在两色开边的单向运动，只有同时接入两枚外点的位置转动。这份运动在牛顿平台上必须产生无界的跨时相关。另一方面，用同一份随机数作单调取样能给出一些跨时上界。两种运动的任意单时刻律相同，以下没有证明它们的联合律相容。

## 有限图上的角速度

取零场铁磁单位球面图，$N\ge2$，$X_i=\sqrt2\,s_i^1,\ Y_i=\sqrt2\,s_i^2$，边作用为 $J_{ij}s_i\cdot s_j$，$J_{ij}\ge0$。固定非负窗 $f$ 和 $\lambda>0$。旋转角 $t$ 限在 $[a,b]\Subset(0,\pi/2)$。在原律上乘
$$
      \exp\{\lambda(\sin t\, X(f)+\cos t\,Y(f))\}
$$
并归一。记 $x_i=|X_i|=r_i\sin\theta_i,\ y_i=|Y_i|=r_i\cos\theta_i$。保留其它色全部真实自旋，故 $r_i$ 固定。给定这些坐标时归一常数仍不随 $t$ 改变。

用[两套开边](../reconnect/rotation.md#结论)的约定，另对每个 $i$ 和 $X$ 外点联一条边，若 $X_i$ 为正，则以概率
$1-\exp(-2\lambda f_i x_i\sin t)$ 打开，否则关闭。另一色相同，将 $x_i,\sin t$ 换成 $y_i,\cos t$。所有开边在给定真实自旋后条件独立。给定两绝对值和两套开边，接入外点的块恒取正号，其余各块的符号独立等概。写 $I_i,H_i$ 为 $i$ 在 $X,Y$ 两色分别接入本色外点的指示，$\mu_t$ 为不记录块符号的律。令
$$
       A_t(p)=\sum_i p_i x_i I_i,\qquad
       B_t(p)=\sum_i p_i y_i H_i
$$
对任意非负窗 $p$ 使用。存在从 $\mu_a$ 启动、时刻 $t$ 恰有律 $\mu_t$ 的过程。$X$ 只开边，$Y$ 只关边，且
$$
      \boxed{\qquad
       \dot\theta_i=I_i H_i,\qquad
          \frac{d}{dt}(X_i^2/2)=x_i y_i I_i H_i .
         \qquad}                                                    \tag{1}
$$
$A_t(p)$ 不减，$B_t(p)$ 不增。每个位置的转动时间是一段区间，允许为空。

具体地，一条闭边 $e$ 的两端已被其余开边接通时记 $d_e=1$，否则取 $d_e=1/2$。连至外点的边也按此约定。$I_i^+$ 表在打开当前边以后读 $I_i$。原图的 $X$ 闭边 $ij$ 及 $Y$ 开边 $ij$ 的变化率分别为
$$
 \begin{aligned}
      q^+_{ij}&=J_{ij}d_{ij}
             (y_i x_j I_i^+ H_i+x_i y_j I_j^+ H_j),\\
      q^-_{ij}&=\frac{J_{ij}(x_i y_j I_i H_i+y_i x_j I_j H_j)}
                                    {\exp(J_{ij}y_i y_j)-1}.
 \end{aligned}                                                       \tag{2}
$$
$X$ 外点的闭边与 $Y$ 外点的开边变化率分别为
$$
 \begin{aligned}
      q^+_{i*}&=2\lambda f_i d_{i*}
                         (\cos t\,x_i+\sin t\,y_i H_i),\\
      q^-_{i*}&=\frac{2\lambda f_i(\sin t\, y_i+\cos t\,x_i I_i)}
                                   {\exp(2\lambda f_i y_i\cos t)-1}.
 \end{aligned}                                                       \tag{3}
$$
零强度边省略。

证明时，真实自旋先按 $\dot X_i=Y_i,\ \dot Y_i=-X_i$ 作共同旋转，对状态测试平均掉其条件开边再求导。设两色符号为 $\sigma_i,\tau_i$。绝对值的角速度是 $\sigma_i\tau_i$，按块符号平均即给 (1)。原边的开边概率微分同[跳率证明](../reconnect/rotation.md#跳率)，在闭边上先要求两端同号，剩余符号的分布等于打开该边后的符号分布。$X$ 外点边的微分将 $2\lambda f_i x_i\sin t$ 的导数乘上 $\mathbf1_{\{\sigma_i=1\}}$，在此事件上该导数为 $2\lambda f_i(\cos t\,x_i+\sin t\,y_i\tau_i)$。$Y$ 外点边的微分取负号，并以开边为参考，产生 (3) 的分母。于是对任一光滑的状态测试 $F$，若 $L_t$ 表示 (1)–(3) 的生成元，则
$$
                     \frac d{dt}\int F\,d\mu_t=\int L_t F\,d\mu_t .
$$

和[反向路径](../reconnect/rotation.md#过程与反向路径)一样，两次跳跃之间解 (1)。每条边最多变化一次。若 $y_i$ 要降到零，则 $I_i H_i=1$ 时至少有一条 $Y$ 开边自 $i$ 发出，其关闭率至少为 $c\,x_i/y_i$，故在碰壁前必跳。反向过程交换 $X,Y$ 及 $t,\pi/2-t$，同样不碰壁。对每一对相邻边态，正向跳率乘当时状态密度等于反向跳率乘邻态密度，按开闭密度比即验。故沿每段确定运动作变量替换，再用这份跳率等式，可将正向初始密度乘路径权精确改成末时密度乘反向路径权。此处密度显含时间，其偏导恰由上面的演化式给出，无额外乘子。对有限次跳跃及跳时积分即得所述边缘律。

## 跨时相关必须无界

取三维最近邻、固定有限 $N\ge3$、[偶周期磁化率端点](../../continuity/endpoint.md)、W 和[可积二荷牛顿尺度](selector.md)。$f$ 用固定光滑非负非零母窗及普通磁单位 $1/(R^3\sqrt{g_R})$，$m_R=R^3 b_R$。以下格距上极限包含在先的偶周期热力学上极限。固定有内点的紧盒 $K$，与 $f$ 支撑有正距。记 $p_{l,z}$ 为母窗 $l^{-3}\phi((\cdot-z)/l)$ 对应的普通磁窗，$\phi$ 非负光滑紧支，在原点足够大的固定邻域上有正下界。对任何满足上述单时刻律、$A_t(p)$ 不减、$B_t(p)$ 不增及 (1) 第二式的运动，必有
$$
 \boxed{\quad
       \limsup_{l\downarrow0}\limsup_R
             \mathbb E\int_K A_b(p_{l,z})B_a(p_{l,z})\,dz=\infty .
        \quad}                                                       \tag{4}
$$
这里 (1) 第二式按时间积分理解，要求保留的第三轴在时间上不变。实际上在 (4) 的左侧对任意一个固定 $t$ 改成 $A_t B_t$ 就有一致上界。

先令
$$
          \Gamma_{R,t}=\frac1{m_R}\sum_i x_i y_i I_i H_i\,\delta_{i/R}.
$$
在 $\mu_t$ 下，$\Gamma_{R,t}(v)$ 是
$T(v)=m_R^{-1}\sum_i v(i/R) X_iY_i$
给定开边状态后的条件均值。任意固定光滑窗下的高矩有界，由无场的[张量矩](../../large-charge/tensorhardy.md#结论)、磁窗次高斯界及 Hölder 即得。对非负窗 $v$ 还有
$$
        \mathbb E_{\mu_t} \Gamma_{R,t}(v)^2
                \le\big(\mathbb E_{\mu_t} T(v)\,
                           \mathbb E_{\mu_t} T(v)^3\big)^{1/2},     \tag{5}
$$
右边按补回块号理解。确实给定开边状态，$T(v)$ 为独立等概符号的非负系数多项式。记此条件平均为帽号，则 $\widehat T\ge0$，$\widehat T^2\le\widehat T\sqrt{\widehat{T^2}}$，且 $\widehat T\,\widehat{T^2}\le\widehat{T^3}$，逐项比较即可。再用 Cauchy 得 (5)。

取 $v=\eta_l(z-\cdot)$，其中 $\eta_l$ 是[临界能量](energy.md#抽象形式)的核。先取格距极限，磁场变成均值沿 $\lambda(\sin t,\cos t,0,\ldots)$ 乘 $G*f$ 的高斯场，$G(x)=|x|^{-1}$，张量变成该场的 $\alpha\int v\,{:XY:}$，$\alpha=1/\sqrt2$。这是无场的联合 Wick 极限按实磁源换律，磁高矩及指数界保证可积性。于是 (5) 中前一项有常数上界，后一项至多 $C/l^2$，因为每色的三根腿至多一条内部核，两根核的乘积可积。此估计在固定 $l$ 的极限中对紧盒上的 $z,t$ 一致，固定 $l$ 时可由稍大正母窗的高矩和光滑窗的连续性处理。故对 $\Gamma_{R,t}$ 在时间积分后的任意联合极限，均有
$$
       \mathbb E\int_K(\eta_l*M_J)^2\le C_K |J|^2/l,\qquad
                  M_J=\lim\int_J\Gamma_{R,t}\,dt                    \tag{6}
$$
于任一时间子段 $J$。具体的联合极限、无时间原子及连续版本同[两色运动](../reconnect/motion.md#固定第三色)。用于紧性的正测度在每个紧盒有固定高矩的时间密度，直接由上述固定窗估计得到。第三色 $Z$ 的真实磁窗保持不变，故读 $X^2-Z^2$ 及 $Z$ 磁场恢复 $P_X=\tfrac12{:X^2:}$，$M_{s,t}=\alpha(P_X(t)-P_X(s))$。各端点的边缘关于无场律有任意固定次密度矩，由实磁源给出。(6) 蕴含[增量上界 (7)](energy.md#磁-wick-平方只需二次界)，所以对 $M=M_{a,b}$，
$$
            \frac1n\sum_{j=1}^n 2^{-j}
                      \mathbb E\int_K(\eta_{2^{-j}}*M)^2\to0 .      \tag{7}
$$
这里用 (2) 时可先放大紧盒。

另一方面，在无外点的原零场状态下记两色块为 $C,D$，按[真交](../reconnect/sign.md#两轴的独立符号)的质量写 $u_C,v_D,L_{CD}$。加实磁场后的内部开边分布只需按
$$
         \prod_C\cosh(\lambda\sin t\,u_C(f))
                         \prod_D\cosh(\lambda\cos t\,v_D(f))
$$
倾斜归一。分子至少为一，分母有常数上界。随后各块独立地以概率
$\tanh(\lambda\sin t\,u_C(f))$ 或 $\tanh(\lambda\cos t\,v_D(f))$ 接入本色外点。因为以第一色为例，取正号的概率乘至少打开一枚外点边的概率正是该双曲正切。

取紧含在 $K$ 内部的小盒。按[交点处两块的质量 (1)](../reconnect/joint.md#在一小盒内选交点)及[同时保留两枚块](../reconnect/clockmass.md#真交点同时看两枚块)，在无场开边律下以
$$
              \sum_{C,D} u_C(f)v_D(f)\,L_{CD}(dx)
$$
选点，在格距及小尺度极限中可保留固定正的平均质量，使两份全块的 $f$ 质量均在 $[c,C]$，且各自在点旁半径 $C_0l$ 的磁质量至少为 $c l^{5/2}$。大质量的上截用两色块质量平方和的高矩及真交速度二矩即可。由于 $[a,b]$ 在开角域内部，对这些块，给定内部状态后两块同时接入外点的概率至少为 $c' u_C(f)v_D(f)$。于是对固定小 $l$，格距极限中
$$
   \liminf_R \mathbb E\int_K
         (\eta_l*\Gamma_{R,t})(z)\,
        \mathbf1_{\{A_t(p_{l,z})\wedge B_t(p_{l,z})\ge c_1/\sqrt l\}}\,dz
                    \ge c_2>0                                      \tag{8}
$$
对时间一致。确实在已选点的 $c_3 l$ 邻域内，$\phi$ 的正底保证了指示，$\eta_l$ 的积分有固定正下界。后三个常数可依赖 $a,b,\lambda,f,K$。

将 (8) 按时间积分。由单调性可把指示换为初末两份 $A_b,B_a$ 的同一事件。其对 $z$ 的积分的期望至多为
$$
             c_1^{-2}l\,\mathbb E\int_K A_b(p_{l,z})B_a(p_{l,z})\,dz.
$$
如果 (4) 失败，Cauchy 给所有充分小的 $l$ 上
$\mathbb E\int_K(\eta_l*M)^2\gtrsim 1/l$。取联合极限时每个固定 $l$ 用速度高矩保留二阶积分。矛盾于 (7)。同时刻的有界性则直接由
$\mathbb E_{\mu_t} A_t(p)B_t(p)=\langle X(p)Y(p)\rangle_t$
以及独立高斯两色的均值给出。

## 固定余轴后的另一份耦合

给定其余各色的全部真实坐标，以 $r_i$ 为两轴合起来的半径。条件 $\theta$ 密度是两个符号铁磁图的配分之积。它在 $\theta_i$ 及 $t$ 联合满足格条件。确实对于 $i\ne j$，点与点的混合对数导数是对边和场相应系数一阶导的协方差，加上显式二阶项。第一轴的耦合和场参数都随 $\theta$ 与 $t$ 不减，第二轴都不增，同一图内的一阶导系数同号。显式混合项也是非负系数铁磁单项式。由 Griffiths 两者均非负。对一个点和 $t$ 的混合导数同理。

因此可在任一有限个时刻用固定更新次序及相同均匀数作逐点条件分位取样，$\theta$ 表随时间不减。对于固定的各时刻，所得 $\theta$ 的联合律在所有时刻的全部坐标上正关联，因为每项随全部所用的独立均匀数不减。每份有限图内的条件密度有正的上下界，故可从统一初值出发多轮取样，再取共同聚点使每份边缘正确。给定 $\theta$ 表，各色开边是各自含外点的 Ising 随机簇图，按同一方法取样，$X$ 开边随时间不减，$Y$ 开边随时间不增。第二色的均匀数反向使用，于是所有时刻的 $X$ 开边和 $Y$ 闭边仍与 $\theta$ 联合正关联。因此这份耦合有
$$
     \mathbb E[A_b(p) B_a(p)\mid r]
        \le\mathbb E[A_b(p)\mid r]\,
                           \mathbb E[B_a(p)\mid r].                \tag{9}
$$
给定 $r$ 即够，因为各条件图只用余轴给出的半径，余轴的边缘律不随角度变。

注意 (9) 右边仍需对 $r$ 平均。这一项可以量化。记 $V_r$ 为给定 $r$ 后的**零场**两轴普通二点。按条件图的共同旋转，第一因子为 $\sin b$ 乘场 $\lambda f$ 的纵轴磁化，第二因子为 $\cos a$ 乘同一磁化。由[单腿实场谱式](current.md#无场时的任意弱探针)，它们都至多为 $C_\lambda V_r(p,f)$。余轴的分布是从原零场余轴分布按条件两轴的实源配分倾斜，固定阶密度矩一致有界，由条件 Jensen 与无场次高斯界即得。

在原零场余轴律下，$\mathbb E V_r(p_{l,z},f)\lesssim1$ 于格距极限。由[条件圆周的双角比较 (2)](../reconnect/cluster.md#固定半径的两窗双角比较)，
$$
 \begin{aligned}
    V_r(p,f)^4&\le 4V_r(p,p)V_r(f,f)
                          \langle X(p)X(f)Y(p)Y(f)\rangle_r .
 \end{aligned}
$$
右边最后一项非负，且在原零场余轴律下的均值为 $O(1)$，这是两色 Wick 矩的极限。三项的任意固定 $L^k$ 范数在格距极限中分别为 $O_k(l^{-1}), O_k(1), O_k(l^{-1})$，用条件 Jensen 和磁窗高矩。对最后一项在一次矩和高矩间插值，再用 Hölder，得 $\limsup_R\mathbb E V_r(p,f)^4\lesssim_\epsilon l^{-1-\epsilon}$。和一次矩插值，再用上述密度矩换回，(9) 给任意固定 $\epsilon>0$ 下
$$
           \limsup_R\mathbb E\int_K A_b(p_{l,z})B_a(p_{l,z})\,dz
                               \lesssim_\epsilon l^{-1/3-\epsilon}. \tag{10}
$$
这个上界仍容许 (4)。

## 三、四分量时的无条件端点比较

$N=3,4$ 时还可将所有坐标分为各至多二维的两块，第一块含 $X$，第二块含 $Y$。仅先抽第一块的总平方半径比例 $q$，另一块比例是 $1-q$。给定 $q$ 两块独立，第一块的实磁源是 $\lambda\sin t\,f$，第二块是 $\lambda\cos t\,f$。对任意有限组时刻，这些 $q$ 仍有一份单调且正关联的联合取样。确实 $q$ 的密度是逐点 Beta 因子乘两张条件图的配分。对二维块，沿实磁源作圆周角原点，边及磁源单项式为余弦。由圆周 Ginibre，其非负均值与两两非负协方差仍给上一节的混合导数格条件。逐点条件分位取样照用，端点的 Beta 因子不妨在该单点先验下考虑，各条件密度仍有固定图上的正上下界。

取这份 $q$ 表后，各个时刻的两块分别按条件律抽样，并按真实自旋补上开边。两块之间使用相互独立的随机数。则
$$
  \boxed{\quad
        \mathbb E[A_b(p)B_a(p)]
                    \le \mathbb E[A_b(p)]\mathbb E[B_a(p)] .
   \quad}                                                          \tag{11}
$$
因为给定所有 $q$，两项的条件均值正是相应的条件图磁化。一维时用 Griffiths，二维时用同一余弦比较，第一份随本块半径上升，第二份随第一块半径下降。故 (11) 由正关联得出。右侧在 $p=p_{l,z}$ 时的格距上极限有一致常数界。

(11) 的构造只保证总平方比例有序，不保证两套真实开边有相应次序。即使在固定余轴的 (9) 中，单调分位取样也没有给出 (1) 的角速度。反过来，在 (1)–(3) 的运动中，增加 $X$ 开边会提高某些位置的转动速度，减少 $Y$ 开边却会降低它。正关联不能直接从两套开边各自只有单向跳跃推出。

## 单点上已经不能沿用关联

即使采用 (4) 所测的带振幅权读数，(1)–(3) 的实际运动也未必满足 (9)。取一枚孤立点，固定其它坐标使两轴半径为一，$f=1$。下列计算也给出先对半径重标后的一般条件反例。取 $L=\pi/2$，让 $a\downarrow0,\ b\uparrow L$。在 $\lambda\downarrow0$ 时有
$$
  \lim_{a\downarrow0,\ b\uparrow L}\mathbb E[A_b(1)B_a(1)]
       =\lambda^2\left(\frac18+\frac7{12\pi}\right)+O(\lambda^3),
       \qquad
  \lim_{a\downarrow0,\ b\uparrow L}\mathbb E A_b(1)\,\mathbb E B_a(1)
       =\frac{\lambda^2}{4}+O(\lambda^3).
                                                                    \tag{12}
$$
第一式的主系数严格大于 $1/4$。半径为 $r$ 时把 $\lambda$ 换成 $\lambda r$，再在两边乘 $r^2$。因而可取开区间内的固定角度和充分小的正 $\lambda$ 使比较失败。

记初角为 $\theta,\ x=\sin\theta,\ y=\cos\theta$。初始角密度相对均匀律为 $1+O(\lambda^2)$。在极端角 $0$，第一色尚未接入，第二色接入的概率为 $\tanh(\lambda y)$。在第一色外点边打开前，两振幅不变，给定第二色起初接入，留到时间 $s$ 的概率为
$$
     \frac{1-e^{-2\lambda y\cos s}}{1-e^{-2\lambda y}}
                        =\cos s\, (1+O(\lambda)).
$$
这是按第一色边尚未开启的运动使用 (3) 的关闭率。第一色开启率是 $\lambda(x\cos s+y\sin s\,H_s)$，其等待因子在全部时间上是 $1+O(\lambda)$。先把末端振幅暂按 $x$ 计算，二次系数为
$$
     \mathbb E_\theta xy(xy+y^2/2)
                               =1/8+1/(4\pi).
$$

若开启时两色同时连接，到角时间 $u\ge s$ 仍未退出的概率为
$$
       \frac{1-e^{-2\lambda\cos(\theta+u-s)\cos u}}
                 {1-e^{-2\lambda y\cos s}}
        =\frac{\cos(\theta+u-s)\cos u}{y\cos s}(1+O(\lambda)),
                        \qquad \theta+u-s<L ,
$$
超过该区间则概率为零。确实在同时接入时 $\theta$ 的速度是一，(3) 第二式恰为分子对数导数的负值。实际增量速率为 $\cos(\theta+u-s)$。故振幅增加所给的二次系数为
$$
 \begin{aligned}
   &\frac2\pi\int_0^Ldu\,\cos u\int_0^u ds
          \int_0^{L-u+s}\sin(\theta+s)\cos^2(\theta+u-s)\,d\theta\\
    &\qquad=\frac1\pi\iint_{\theta+h\le L}
       \cos^2(\theta+h)
           [\cos\theta\cos h+(L-h)\sin(\theta-h)]\,d\theta\,dh
            =\frac1{3\pi}.
 \end{aligned}
$$
第一步取 $h=u-s$ 并积去 $s$，两角非负。末步互换 $\theta,h$ 取平均，方括号的第二项化为 $(\theta-h)\sin(\theta-h)/2$。在 $\theta+h=v$ 上按 $d\theta$ 积分两项之和为 $\sin v$。这给出 (12) 的左式。右式由单点磁化的一阶项直接得到。所有概率比中的误差对所列开区间一致，通过两端角取限时也可直接以有界性及上述一跳积分作支配。

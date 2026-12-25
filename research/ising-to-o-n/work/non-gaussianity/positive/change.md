# 条件化于整条路径上的筛选时多出哪些系数

**研究推导，待复核。** 本页给出[终时保留事件](prune.md#保留整条轨迹与当前时刻的比较)对[三阶校正的微分](transport.md#只除去前三阶)所产生的全部改动。特别，除了已有信号的后验变化，还有观察创新中的附加漂移。下面给出控制这一项的一份充分条件，尚不在全部距离上验证它。

## 在原概率与保留概率下观察

取有限维有界信号 $Q$，以 $\mathcal D$ 表包括 $Q$ 的全部原图资料。在已经给定的初始资料之后，使用独立于 $\mathcal D$ 的标准布朗运动 $B$，观察
$$
         dY_i=\sqrt{\lambda_i}Q_i\,ds+dB_i .
$$
速率有界且按当前观察可预测。可只列正在活动的坐标。为明确滤过，假设观察由初始资料、$\mathcal D$ 和噪声逐步生成，给定 $\mathcal D$ 后观察及噪声的过去相互确定，例如使用逐段指定的算法。记 $\mathcal Y_s$ 为带初始资料的观察历史，$\mathcal H_s=\mathcal D\vee\mathcal Y_s$。在本页 $\mathcal H_s$ 一开始便含有**整个原图**，不同于前页随位置逐步增加的资料。

令 $G$ 为任一终时筛选事件，$p=\Pr(G)>0$，以 $\nu^G$ 为条件于 $G$ 的概率。可先把 $\mathbf1_G$ 对 $\mathcal H_M$ 作一次投影，因而允许 $G$ 还使用独立的其它种子。存在 $\mathcal H_s$ 可预测的向量 $v_s$，使在 $\nu^G$ 下
$$
  \boxed{\quad
        dY_i=(\sqrt{\lambda_i}Q_i+v_i)\,ds+dB_i^G,\qquad
           \mathbb E^G\int_0^M |v_s|^2 ds\le 2\log(1/p)
         \quad}                                                     \tag{1}
$$
其中 $B^G$ 是 $\mathcal H$ 下的标准布朗运动。

确实令 $D_s=\Pr(G\mid\mathcal H_s)/p$，表示 $dD=D v\cdot dB$。到 $D$ 首次为零以后取 $v=0$，这些轨迹在 $\nu^G$ 下不出现。变测度公式给出第一式，对 $D\log D$ 作 Itô 公式得到
$$
     \tfrac12\mathbb E^G\int |v_s|^2ds
       \le \mathbb E[D_M\log D_M]-\mathbb E[D_0\log D_0]
       \le \log(1/p),
$$
可先在 $D$ 接近零以前及积分有界时停止。此处也允许初始资料的边缘随 $G$ 改变。

以下 $E_s$ 均为 $\nu^G$ 下给定 $\mathcal Y_s$ 的条件均值。置
$$
        \chi=v-E_sv,\qquad \alpha_s^2=E_s|\chi|^2,
        \qquad dW_i=dY_i-E_s[\sqrt{\lambda_i}Q_i+v_i]\,ds .
$$
于是 $W$ 为观察创新，$\mathbb E^G\int\alpha_s^2 ds\le2\log(1/p)$。对有界原图读数 $F$，
$$
       dE_s F=\sum_i E_s[F(\sqrt{\lambda_i}(Q_i-E_s Q_i)
                                              +\chi_i)]\,dW_i .
                                                                    \tag{2}
$$
为说明表示性质，可先在原概率下把观察漂移拿掉，给定初始资料以后观察为标准布朗运动。因此在 $\nu^G$ 的观察滤过上仍有创新表示，只需对条件密度正的部分局部化。(2) 的系数由将 $F$ 乘一次可预测的观察积分再取期望得到。$v$ 允许依赖已经给出的观察路径，不需要它只是 $Q$ 的确定函数。

## 三阶校正

用[原有记号](transport.md#只除去前三阶) $V,T,G_F,U_b,B_j(F)$，现在全在 $\nu^G$ 后验内定义。以 $[\,\cdot\,]_{\le3}$ 表 Taylor 截至三阶，下标 $>3$ 表余项。取
$$
 \begin{aligned}
  \mathcal W(z)&=\exp(z\cdot Q-T(z)),\qquad
             W_j=\nabla^j\mathcal W(0),\\
  A(z)&=\sqrt\lambda(U_1+U_2+U_3),\qquad
          D(z)=\left[\frac{E_s[\chi e^{z\cdot Q}]}{E_s e^{z\cdot Q}}
                                                    \right]_{\le3},\\
  h_0(z)&=\sqrt\lambda(\nabla G_F-U_3G_F),\qquad
       h_1(z)=E_s[\chi F\mathcal W(z)]-D(z)G_F(z).
 \end{aligned}
$$
其中 $\sqrt\lambda$ 逐坐标乘，$A,D,h_0,h_1$ 均为向量。此处 $D(z)$ 为多项式，在这个段落中不再用到前面的密度过程。因为 $\exp(V-T)$ 从常数一以后到三阶全为零，
$$
         D(0)=0,\qquad \nabla^b D(0)=E_s[\chi W_b]
                                              \quad(1\le b\le3).
$$
于是
$$
 \boxed{\quad
    dG_F=(h_0+h_1)\cdot dW-
       \left((A+D)\cdot(h_0+h_1)
                  +\tfrac12[(A+D)\cdot(A+D)]_{>3}G_F\right)ds .
             \quad}                                                \tag{3}
$$
事实上 $dV$ 的噪声系数为
$$
     b(z)=\sqrt\lambda(\nabla V-E_sQ)
                    +\frac{E_s[\chi e^{z\cdot Q}]}{E_s e^{z\cdot Q}}.
$$
其漂移为 $-b\cdot b/2$。取至三阶时 $b$ 化为 $A+D$，而 $b\cdot b$ 化为 $[(A+D)\cdot(A+D)]_{\le3}$。再按 (2) 对 $e^{-T}E_s[F e^{z\cdot Q}]$ 作乘积微分即得 (3)。

完全展开形成
$$
  \begin{aligned}
    dG_F ={}& h_0\cdot dW
        -\left(A\cdot h_0+\tfrac12[A\cdot A]_{>3}G_F\right)ds\\
       &+h_1\cdot dW\\
       &-\big(D\cdot h_0 + A\cdot h_1+D\cdot h_1
                 +[A\cdot D+D\cdot D/2]_{>3}G_F\big)\,ds .
  \end{aligned}                                                     \tag{4}
$$
首行就是[未改律时的系数 (1)](transport.md#只除去前三阶)，但使用了当前后验。对 $dK_b$，$b=2,3$，同样从 $dV$ 取系数，新增噪声为 $E_s[\chi W_b]$，新增漂移为 $-[A\cdot D+D\cdot D/2]$ 的相应导数。

## 新噪声所需的界

在[按间隙继续的递进](ladder.md)里，固定时刻把第 $j$ 阶表乘上
$$
            M_{j,I}(s;\mathbf x)=\sqrt{
                      \rho_j(\mathbf x)\mathbf1_{\{x_1\in I\}}
                                               w_{\mathbf x}(s)}
$$
作为对角算子。取 $I$ 为整个区间时去掉指示。令
$$
      \Gamma_{j,I}(F)=
             E_s[(M_{j,I} F W_j)(M_{j,I} F W_j)^{\mathsf T}].
$$
则
$$
    \boxed{\quad
        \big\|M_{j,I}E_s[\chi F W_j]\big\|_{\rm HS}^2
                      \le \alpha_s^2\|\Gamma_{j,I}(F)\|_{\rm op}.
         \quad}                                                     \tag{5}
$$
确实先在每个噪声坐标上对任意单位表使用 Cauchy，取上确界，再按噪声坐标求平方和。这里没有把同一时刻已启用的坐标个数乘在右边。

### 一份量级检验

例如令 $1-p\le\exp(-L^\beta)$，$L\asymp n^\kappa$，$0<\beta<1/10$。在 $\int\alpha_s^2 ds$ 达到 $\exp(-L^\beta/2)$ 时停止，(1) 表明其发生概率至多 $C e^{-L^\beta/2}$。若在所需的时刻有
$$
            \|\Gamma_{j,I}(1)\|_{\rm op}^{1/2}
                          \le j^{0.4 j}n^C w(I)^\delta,
                                                                    \tag{6}
$$
则用于[随机终点的平方函数](phase.md#每一份表自己的终点)中的 $E_s[\chi W_j]$ 满足
$$
 \left(\int_0^\tau
          \|M_{j,I}E_s[\chi W_j]\|_{\rm HS}^2\,ds\right)^{1/2}
             \le C e^{-L^\beta/8}
                           n^{-d_4}\sqrt{j!}\,u^j w(I)^\delta     \tag{7}
$$
于 $4\le j\le J$ 的全部范围，条件是 $u=n^{-\gamma}$ 且 $0<\gamma<\kappa\beta/20$。确实
$$
         \sup_{j\ge1}
             \frac{j^{0.4j}}{\sqrt{j!}\,u^j}
            \le\sup_{j\ge1}
                   \left(\frac{\sqrt{\mathrm e}}{u j^{0.1}}\right)^j
            \le \exp(Cu^{-10}) .
$$
最后上界的对数是 $o(L^\beta)$。甚至再乘任意固定次 $j$ 的幂并对 $j$ 求和也仍有 (7) 的指数余量，把 $j^{-0.1j}$ 的一小部分留给求和即可。

这里 (6) 是额外输入。在[固定未来表](seam.md#终止条件)的空带情形可对角度和频带另作估计，但在 (5) 中，$w_{\mathbf x}(s)$ 只要求各槽尚未结束。除非还有其它控制，不能把这里所有标签强制移到该空带以外。

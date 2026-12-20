# 指数小的误判概率与远处弱记录

在[多个位移](offset.md)的假设下取 $k=2i$、$J_L\le i\le L/12$，沿其中指定方向定义原柱 $P$、加长柱 $Q_k$、平移柱 $P_k$。这里说明[弱记录的恢复](../center-plane/record.md)如何保留大位移的指数分辨率。把一份例外概率**只删去一次**，即使同时考察多条带也不需要按带数支付这项概率。

## 一　双侧比较

设
$$
           i<a\le b<m,\qquad i+m\le\lfloor L/3\rfloor .
$$
记 $D_m=[i-m,i+m]$，$S_j=\{i-j,i+j\}$，仍省去横截面。在 $a\le j\le b$ 的 $S_j$ 上作逐点独立高斯观测 $Y_x=\sqrt{t_j}\,s_x+Z_x$，写 $W=\sum_{a\le j\le b}\min(1,t_j)$。给定固定 $a,b$ 并非必要，只要下面每一组观测均用同一个 $m$。

令 $h_i=(2-\epsilon_L)k\log i$，取[指数分辨 (1)](offset.md#一同一份事件上的指数分辨)的 $E=E_{i,2}$。对任意固定 $\eta>0$，存在常数 $C_\eta$，使在
$$
                        W\ge C_\eta k\log^2(2L)                       \tag{1}
$$
时，有两份不依赖观测选法的次概率 $\widetilde P\le P$、$\widetilde P_k\le P_k$，质量均至少 $1-\eta$，且有一个只读 $Y$ 的函数 $g\in[0,1]$ 满足
$$
 \boxed{\qquad
       \mathbb E_{\widetilde P}[\mathbf1_E/(g(Y)+e^{-h_i})]\le 2,
          \qquad \mathbb E_{\widetilde P_k}g(Y)\le 2 e^{-h_i}.
 \qquad}                                                             \tag{2}
$$
次概率期望均未归一。$C_\eta$ 可依赖模型。若 $W/(k\log^2 L)\to\infty$，可使 $\eta=o(1)$。这里要求有足够长的外带，与[完整中间切口](offset.md#二外层的两种中间记录)的可用位置不同。

**证明。** 将三柱先限制到 $D_m$。在 $Q_k$ 中两臂关于 $i$ 对称，$P,P_k$ 相对于它的密度仅依赖 $S_m$，记为 $\rho,\rho'$。用[多步端面位移 (7)](shift.md#三偶数步的移动)，有
$$
 \begin{aligned}
 D(P_{D_m}\Vert(Q_k)_{D_m})
  &=D((P_k)_{D_m}\Vert(Q_k)_{D_m})\\
  &= k M_{i+m,k}+\log(Z_{2L+k}/Z_{2L})
                        \le C k\log^2(2L).
 \end{aligned}                                                       \tag{3}
$$
最后用 $M_{i+m,k}\le M_{j,k}\le V_j$，在 $L/3$ 至 $L/2$ 上对 $j$ 平均，使用[一步代价总界](fisher.md#五对实层求和)中的 $\sum_{1\le j\le L/2}V_j\le q_L$。配分比至多一。取 $M=C_\eta' k\log^2(2L)$，删去 $P$ 中 $\rho>e^M$ 的样本和 $P_k$ 中 $\rho'>e^M$ 的样本。由 (3) 及对数密度比负部的期望至多一，总会各保留至少 $1-\eta$ 的质量。可用同一规则在全柱上定义两份次概率。

在 $Q_k$ 中写
$$
    u=Q_k(E\mid s_{S_m},Y),\qquad g(Y)=Q_k(E\mid Y).
$$
第一条件核也适用于两份次概率，因为只改变了 $S_m$ 上的权。按[带噪互信息](../continuity/noisy-path.md#在所有分量上加噪声后的远区影响)，
$$
      \mathbb E_{Q_k}|u-g|^2
                  \le C L^4 e^{-c W}.
$$
事件 $E$ 只读第 $0,i$ 层，它们到外层的所有路都付 $W$。所以在两份次概率下，$\mathbb E|u-g|\le C L^2 e^{M/2-cW/2}$。取 (1) 中的常数充分大使此值至多 $e^{-h_i}$。于是
$$
   \mathbb E_{\widetilde P}\frac{\mathbf1_E}{g+e^{-h_i}}
      =\mathbb E_{\widetilde P}\frac{u}{g+e^{-h_i}}
                                  \le1+ e^{h_i}\mathbb E_{\widetilde P}|u-g| ,
$$
另一份中 $\mathbb E_{\widetilde P_k}g\le P_k(E)+e^{-h_i}$。这就得到 (2)。

## 二　一侧比较

用 $D_m=[-L,m]$，只观测 $a\le j\le b$ 的正臂，$i<a\le b<m\le\lfloor L/3\rfloor$。用 $Q_k$ 代替 $P_k$，$E_{i,1}$ 代替 $E$。则 (1)、(2) 仍成立，第二份律无需删去任何样本。确实在 (3) 只须使用 $k M_{m,k}+\log(Z_{2L+k}/Z_{2L})$，其余证明相同。

## 三　给定同一张实层的两种方向

另取 $X=X_i$，从它开始向内或向外读 $m$ 层，$2i<m$ 且 $i+m\le\lfloor L/3\rfloor$，记两份真实路径律为 $R_-,R_+$。按路径时刻 $0,1,\ldots,m$ 识别各坐标，保留未经观测的 $X$，其余只在 $a,\ldots,b$ 使用上述观测。取 $E_{i,2}$，把其中原柱的 $X_0$ 理解为路径时刻 $i$ 的变量。则
$$
                    R_+(E_{i,2})\le e^{-h_i},
$$
因为 $R_+$ 的时刻 $(0,i)$ 在关于 $i$ 反射后，正是平移柱中 $(X_i,X_0)$ 的边缘。由[原柱的反熵 (1)](../center-time/reverse.md#同一对路径的两个相对熵)，
$$
             D(R_+\Vert R_-)\le 2i(V_{i+m}-R_i).
$$
两份密度比只读时刻 $0,m$。所以这次可以直接以 $R_-$ 为参考，只删去 $R_+$ 的部分。若
$$
           W\ge C_\eta [\,\log(2L)+h_i+2i(V_{i+m}-R_i)\,],            \tag{4}
$$
则有 $g(X,Y)$ 使 (2) 对 $R_-$ 和 $\widetilde R_+\le R_+$ 成立，$R_-$ 不作截断。证明时在[互信息界](../continuity/noisy-path.md)中精确给出 $X$，只估计时刻 $i$ 和 $m$ 的条件互信息。时刻 $m$ 与 $X$ 的给定保证三处条件核相同，余下步骤同第一节。也可在更外面的一段位置取 $m$，用 $V_{i+m}$ 的平均界保证 (1) 型的量级。

## 四　任意共同实现下的距离

第一、二节在两份原柱的任意耦合上，第三节在两份路径的任意**同起点**耦合上，记相应信号为 $s,s'$。令
$$
                     f(s)=\mathbb E_Z g(Y)
$$
在第三节还固定共同的 $X$。由 Jensen，(2) 第一式对 $f$ 仍成立，第二式直接对 $f$ 成立。若考虑不超过 $L^p$ 组满足统一下界的观测，取 $u=(p+5)\log(2L)$。除去一份至多 $2\eta+O(L^{-4})$ 的总概率后，在原柱的 $E$ 上，所有这些观测均满足
$$
                   f(s)\ge e^{-u}-e^{-h_i},\qquad
                              f(s')\le e^{-h_i+u}.
$$
这里 $\eta$ 只按删去的原样本计一次；若只截断一份律，则总概率中的 $2\eta$ 可改为 $\eta$。因为 $h_i\gg u$，用[高斯平移 (5)](offset.md#二外层的两种中间记录)，
$$
  \boxed{\qquad
     \sum_{\text{被观测的点 }x} t_{j(x)}\,|s_x-s'_x|^2
                    \ge (2-o(1))h_i=(4-o(1)) k\log i .
  \qquad}                                                            \tag{5}
$$
一切概率估计均对固定 $i$ 使用，未同时删掉不同位移的例外集合。取 $\eta$ 比 $P(\mathcal A_L)$ 的正下极限小得多，(5) 就给出统一正概率下界。第三节因首份路径未删样本，使用它在原柱上的 $E$ 概率即可。

这里指数小的误判概率针对截断后的第二份律。若第二份也有截断，不能在原律下直接声称同样的误判概率；(5) 把该损失单独保留在例外概率中。

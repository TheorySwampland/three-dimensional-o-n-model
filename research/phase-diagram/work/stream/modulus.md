# 活动键有右余量时，撤去弱轴实场的幂次费用

研究推导，待复核。沿[实际平面参数](cone.md)，$\gamma\ge\kappa>0$，真实单点易面 $u\ge0$，共同被动场 $h\in[0,1]$，三、四分量。记活动场 $t\ge0$ 的体压强为 $p_\gamma(t,h)$，略去不变的 $\kappa,u$。以下较[撤场的局部比较](front.md#已有活动磁化时的定量撤场)在被动场下右端无序时更强。

## 结论

令 $\Delta>0$，键强在固定正紧段，假设
$$
                 \mathcal M(\gamma+\Delta,\kappa,u,h)=0 .
$$
则对 $0<t\le1/2$ 有
$$
 \boxed{\quad
    \frac{p_\gamma(t,h)-p_\gamma(0,h)}t
       \le C[t\,L(t)/\Delta]^{1/5},\quad
  \begin{cases}
       L(t)=1,&N=4,\\
       L(t)=\log(2+\log(1/t)),&N=3 .
  \end{cases}
       \quad}                                                       \tag{1}
$$
当 $h>0$ 时，记 $B=h m_\kappa(h)$，$m_\kappa$ 是各向同性 $\kappa$ 的正场磁化。则
$$
                 \mathcal M(\gamma,\kappa,u,0)
                              \le C[B L(B)/\Delta]^{1/6}.           \tag{2}
$$
若右侧不是小量直接增大常数。只在需要增压上界时使用高于零的 $t$，定理的前提是实际被动场 $h$ 下活动方向无自发磁化。

## 两场比较在另一轴有场时的用法

证明沿用[分散路径](../enhancement/flow.md#一束分散的路径)。先在有限偶周期、任一活动键强 $\gamma'\in[\gamma,\gamma+\Delta]$，比较同一被动场 $h$ 下的活动场 $t$ 与零场。记高低场的活动点积核 $F,G$，波浪号为去掉第二个端点的半径。$M=E_{t,h}X_0$，$D=(E_{t,h}-E_{0,h})a_0$。仍有
$$
             \widetilde F\ge F\ge M^2,\qquad
                    \widetilde G\asymp G,\qquad G(e_1)\ge c>0 .
$$
第一项只需活动角的正关联与两块径向律格条件。没有使用两轴同时有场时的 $F\le2M^2+G$。有 $M\ge c t$，由活动圆周只留单点的场再积分真实半径即得。

四分量[角流 Gram 比较 (1)](../enhancement/cross.md#结论)与三分量[较小余量版本 (1)](../loading/minimum.md#结论)保持。两份共有的被动场在无序对中是被动的和项，四分量接一个固定角为零的端，三分量按[实号公式](axis.md#实符号的一侧标号)取固定端 $\delta=\sigma=1$。这不动活动实角层的模平方或混合积。给定本点半径的导数多一项来自被动场，符号有利。单点势并入半径律，密度仍一致可比。高场四腿的配对上界可沿原文接活动鬼点，[两荷稳定性](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)仍允许原有被动场及非负单点易面。亦可用[多标签交换](../../../ising-to-o-n/work/large-charge/labelexchange.md#多标签交换)，在实轴上另加的 $-u|Q|^2$ 是对数凹单点权，线段定位不变。给定半径表后活动场配分比递增，故同一表耦合与端点逆矩证明仍适用。

## 不需要点值红外界

在所给终点，零场盒平均由[非零频率及零模](transfer.md#用局部平方读出体磁化)控制。活动键的单调性使整个区间在每个固定大小的盒上都有
$$
        \sum_{|x|_\infty\le l}G(x)\le C l^2
$$
对充分大周期成立，门槛可读 $l$。确实先对两倍盒用平均平方，非负核在原盒内的每个平移均有固定比例交叠。以下固定 $t$，只用 $l\le C t^{-2}$，故可同时满足。

从 $e_1$ 起，按[分散路径](../enhancement/flow.md#一束分散的路径)取正卦限路径，终点步数在 $[R,2R]$ 整数中均匀选，$R=\lceil C_1 M^{-2}\rceil$。每个终点概率至多 $C/R^3$，所以终点的 $U=\widetilde G/\widetilde F$ 均值至多 $C/(R M^2)$，取 $C_1$ 充分大使之至多 $U(e_1)/2$。记 $\tau_i(x)$ 为经过 $x\to x+e_i$ 的概率，
$$
        \tau(x)=\sum_i\tau_i(x)
            \le C(1+|x|_\infty)^{-2}\mathbf1_{\{|x|_\infty\le3R\}} .
$$
对两段二进壳，半径分别为 $l\le b$，先对大壳的 $y$ 积分 $\tau(y)G(x-y)$，由盒和至多 $C b^{-2}b^2=C$，再对小壳的 $x$ 求和至多 $C l$。加上中心壳并对所有二进半径求和即得
$$
                   \sum_{x,y}\tau(x)\tau(y)G(x-y)\le C R .
$$
在原文 (2) 对三分量取 $k=\lceil C_2\log(2/t)\rceil$，则
$$
                  1\le C(D+e^{-c k})\,L(t)M^{-4} R
$$
四分量没有指数余量。由 $M\ge ct$ 取 $C_2$ 充分大，两者均得 $D\ge c M^6/L(t)$。

## 对活动键积分

写 $\Pi$ 为有限周期的每点活动增压。给定表后的活动点积随场不减，又能以其低场条件均值支付本点的半径平方差，如[实际支付](cone.md#在各条参数路线上读出磁化)。因此
$$
         \partial_{\gamma'}\Pi\ge c D
                 \ge c L(t)^{-1}(\Pi/t)^6 .
$$
沿段积分 $-\Pi^{-5}$，取体极限即证 (1)。被动零场时的活动磁化由压强割线上估，而
$$
      p_\gamma(t,0)\le p_\gamma(t,h),\qquad
      p_\gamma(0,h)-p_\gamma(0,0)\le B
$$
由反号与被动场单调性。最后一项先把活动键降至 $\kappa$，单点易面降至零，这些都提高被动均值，见[真实被动场](torque.md#带有方向的-ward-式)。故
$$
           \mathcal M(\gamma,\kappa,u,0)
                  \le C[t L(t)/\Delta]^{1/5}+B/t .
$$
在小量范围取 $t=(B^5\Delta/L(B))^{1/6}$，此时 $\Delta\gtrsim B L(B)$，从而 $L(t)\lesssim L(B)$，得 (2)。

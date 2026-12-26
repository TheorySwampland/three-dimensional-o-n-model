# 恒源下的局部修复成本

**研究引理，推导待复核。** 沿用[恒源窗口](descent.md)、[面惩罚](packing.md)和[局部闭面试探 (1)](oscillation.md#结论)。固定一套已重选的锐窗。物理质量和实恒磁源在实紧集内，每层充分大的共同容许环面，$V$ 为物理体积，原增广概率按恒源倾斜归一后记为 $\mathbb P_H$。令 $a=a_j,\ g=g_j,\ \ell=\ell_j$，本层格站数为 $n^3=V/a^3$。取事件 $\Omega$ 如下。

* $j<N$ 时 $\Omega$ 是[全成功及加窄终点](descent.md#结论) $E_j^+$ 的任意正概率子事件，故 $|Z_j|\le\ell^2$ 且 $|X_j|\le C_*\ell^6$。
* $j=N$ 时不要求任何角窗口，只要求 $\Omega$ 中 $|Z_N|\le\ell^2$。
* 两种情形都要求 $\Omega$ 内三个磁通周期满足 $|K|\le B_*V^{2/3}$，$B_*$ 是固定常数。$X=X_j$ 为本层真实闭面，故各方向平均绝对值至多一，见[均值界](packing.md#一份同时的面惩罚)。

写 $\mathbb E_\Omega$ 表 $\mathbb P_H$ 条件于 $\Omega$，定义
$$
         \delta=-V^{-1}\log\mathbb P_H(\Omega),\qquad
         L=\ell^5,\qquad\Lambda=\ell^{15/4}.
$$

## 结论

取 $\eta_j$ 使无移除终点的实际对数密度与折叠作用的误差至多 $\eta_j V$，无关场的常数略去，见[窗口内密度 (2)](descent.md#从一层停止到下一层)。在 $j=N$ 取 $\eta_N=0$。有
$$
   \boxed{\qquad
      \frac1V\mathbb E_\Omega B_j(X)
       \le C\left(\delta+\eta_j+\exp(-c\ell^{5/4})\right).
          \qquad}                                                  \tag{1}
$$
这里 $B_j=\sum_p L(|X(p)|-L)_+$。后面逐层使用时，$\delta$ 是此前高层限制已经造成的每体积损失，未含实恒源本身的熵。

## 多个不交试探

在[局部试探 (1)](oscillation.md)中，$j<N$ 取 $T=\ell^{1/4}$，$j=N$ 用 $\mathcal M=1,T=\infty$。给任意实 $s\ge\Lambda$ 和不交立方族 $Q_i$，记 $m=\sum_i|Q_i|$。证明
$$
   \mathbb P_H\{\Omega,\ D_{Q_i}(X)>s\ \text{对每个 }i\}
                       \le \exp(2\eta_j V-c s^2 m).                \tag{2}
$$
试探集合是其张成空间中一个对称凸体，维数至多 $3|Q_i|$。以该凸体的范数取半径 $1/2$ 的网，数目至多 $5^{3|Q_i|}$，由半径 $1/4$ 的体积比较即得。每份网点 $\psi_i$ 可预先固定一份支在 $Q_i$ 的实原始势 $w_i$。

若 $D_{Q_i}(X)>s$，可在网中取 $(\psi_i,\mathcal M X)>s|Q_i|/2$，由先最大化再近似得到。固定一组这样的网点。将各键乘以
$$
     \exp\big(-ig\alpha s\sum_i w_i\big),\qquad
       Y=X-\alpha s\sum_i\psi_i ,
$$
$\alpha>0$ 取充分小的固定常数。这是固定的 Haar 平移。各个体积和面二阶范数在不交盒上可相加，$Y$ 与 $X$ 之差恰当，三个周期及恒源权严格不变。

在 $j=N$，把最细整数按支切同时平移，使 $Y$ 就是新的真实归一面。具体地，键实代表的改变为上述实位移减 $2\pi$ 乘整数键表，将该整数键表的外差分加到原整数面上即可。这是 Haar 与计数乘积测度的保体积双射。在 $j<N$，由二阶试探上界及 $\|\mathcal M X\|_\infty\le C\ell^6$，事件非空时必有 $s\le C\ell^6$。故
$$
                    \|Y\|_\infty\le C\ell^{6+1/4}.
$$
因此 $gY$ 仍为实际主角。像点落在原终点窗口 $\mathcal W_j$，允许超出加窄条件。确实半径 $O(\ell)$ 的径向树每键只需用固定条带宽度的一份矩形扫面，故实角至多 $C g\ell^{7+1/4}$，满足[终点窗口的余量](descent.md#修复的像与高斯核)。标量原值不动。这里不要求 $\|w_i\|_\infty$ 有界。

按[折叠作用的二次部分及余项](coarseform.md#能量之差)，
$$
  \tfrac12(Y,\mathcal M Y)-\tfrac12(X,\mathcal M X)
         \le -\tfrac\alpha2 s^2 m+C\alpha^2 s^2 m .
$$
其余项增加至多 $C\ell^7 m$。因为两份标量都受限，逐站的余项至多 $C(1+\ell^4)$，且仅需计入半径 $O(\ell)$ 的折叠球触及变化键的站点。最细层直接用标量跳跃。先选 $\alpha$，再用 $s^2\ge\ell^{15/2}$，足以支付余项及网点数。

积分时先用 $\Omega$ 的必要条件，舍去任意其余限制，包括对较粗辅助噪声的所有限制。在 $j<N$ 只保留 $E_j^+$，把上方数据积掉得到窗口正密度。换元后的积分只要求原窗口 $\mathcal W_j$ 及上方成功，按同一实际概率至多一，来回比较各付 $\eta_j V$。在 $j=N$ 直接按原始密度。取所有网点的并即得 (2)。

## 从试探到振荡

记 $D^*(x)$ 为所有包含 $x$ 的立方中 $D_Q$ 的最大值。对于 $D^*(x)>s$ 的每一点取一只见证立方。按边长递减保留不交者，三倍扩大后覆盖所有这些点，故保留的体积之和至少为总点数乘一固定常数。将 (2) 用在所有不交族，得充分小的 $c_0>0$ 使
$$
 \begin{aligned}
   \mathbb E_H\left[\mathbf1_\Omega
         \exp(c_0s^2\#\{D^*>s\})\right]
        &\le e^{2\eta_j V}
                 \prod_{Q}(1+e^{-c s^2|Q|/2})\\
        &\le \exp(2\eta_j V+C n^3 e^{-c' s^2}).
 \end{aligned}
$$
空族也包括在内。第二行只用每种边长至多 $n^3$ 种位置。按 $\Omega$ 归一并用 Jensen，再用[振荡控制 (2)](oscillation.md#结论)，得到某个 $C_0$ 使对 $s\ge C_0\Lambda$
$$
          \mathbb E_\Omega\#\{X^\#>s\}
               \le\frac{CV}{s^2}
                    \left(\delta+\eta_j+e^{-c\Lambda^2}\right).
                                                                    \tag{3}
$$
这里已吸收格点密度 $a^{-3}$。

## 从振荡到绝对值

从整个环面开始，将各坐标边长近半划分，逐级直至单站。定义 $M(x)$ 为包含该点的各级盒上 $|X_Q|$ 的最大值，取平均后才取模。对任意 $u\ge2$ 和 $s>0$，有
$$
    \#\{M>u+C_1s\}\le
              \tfrac12\#\{M>u\}+\#\{X^\#>s\}.                     \tag{4}
$$
取各最大盒 $Q$ 使 $|X_Q|>u$，根盒均值模不超过 $\sqrt3$。若盒中没有 $X^\#\le s$ 的点，就由末项支付。
若有这样的点，则 $Q$ 和父盒上均值振荡都至多 $C s$。这里划分所得长方体均可外包于体积至多固定倍的立方，均值振荡至多放大固定倍。由父子体积比得 $|X_Q|\le u+C' s$。在 $Q$ 内达到 $M>u+C_1 s$ 的最大子盒上，$|X-X_Q|$ 的平均都大于 $(C_1-C')s$。由总平均界，取 $C_1$ 充分大，这些子盒的总体积至多 $|Q|/2$。得 (4)。

给 $v\ge L$，从门槛 $v$ 起按 (4) 降低，依次取
$$
     s_k=C_0\Lambda+c_* v 2^{-k/3},\qquad
                   0\le k<K=\lfloor c_* v/\Lambda\rfloor.
$$
取 $c_*$ 充分小则所有 $C_1s_k$ 之和至多 $v/2$。用 (3) 时各项因子 $2^{-k}/s_k^2\le C v^{-2}2^{-k/3}$，保持可和。因此
$$
       \mathbb E_\Omega\#\{|X|>v\}
           \le C n^3 e^{-c v/\Lambda}
              +\frac{CV}{v^2}
                       \left(\delta+\eta_j+e^{-c\Lambda^2}\right).
$$
已用单站读数给 $|X|\le M$。从 $v=L$ 积分至无穷再乘 $3L/V$，由 $L/\Lambda=\ell^{5/4}$ 得 (1)。

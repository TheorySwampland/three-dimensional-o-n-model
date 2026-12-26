# 真二荷剂量使质量开口时普通磁场看见真实质量

**研究推导，待复核。** 取[无柱界的共同剂量列](onset.md#共同列上的二分)，$X_R,Y_R$ 是临界一、二荷盒和，$\Gamma_R=\sqrt{R^3Y_R}$，
$$
    B_R(t)=\beta_\chi-t/\Gamma_R,\qquad
    \mu_R(t)=R m(B_R(t)),\qquad t\ge0 .
$$
每个固定有界剂量段只用足够大的 $R$。$M(t)$ 是[同列磁核](family.md#一列上的全部剂量) $G_t$ 的正距可见谱底。以下几项都**不要求标准柱曲率上界**。

## 结论

1. 不需纪录，在全部半径上对任意固定有限剂量段，
   $$
        \boxed{\qquad
           F(\mu_R(t))\ \text{一致 Lipschitz},\qquad
       F(u)=
        \begin{cases}
           u^2,&0\le u\le1,\\
           u^{3/2},&u\ge1.
        \end{cases}
        \qquad}                                                     \tag{1}
   $$
   常数可取模型常数，只需 $R$ 大到整段逆温仍充分接近 $\beta_\chi$。故质量曲线在零端有平方根模，正质量段为 Lipschitz。
2. 在上述共同复返列，**只要某个固定剂量的原格缩放质量有正上极限**，便有
   $$
      \boxed{\qquad
         \mu_R(t)\longrightarrow M(t)=:\mu(t)
           \quad\text{紧剂量段一致},\qquad
         0<\mu(t)<\infty\quad(t>0).
      \qquad}                                                       \tag{2}
   $$
   $\mu(0)=0$，$\mu(t)$ 在零、无穷两端均为 $t^{1/(3-y)+o(1)}$。特别地，(2) 不需假设原格每个格距的单颗原子都保留固定比例。对正质量剂量，普通磁词生成空间的真空正交补谱底为 $\mu(t)$，非零荷 $q'$ 的谱底是 $|q'|\mu(t)$，两个中性部分各为 $2\mu(t)$，由[磁配对与聚簇](../mass/limit.md#不借用粒子极点的谱底)。
3. 若共同复返列相反满足 $\mu_R(t)\to0$ 于所有有限剂量，(1) 仍成立。以下未由此推出 $M(t)=0$。另有[零热信号](response.md#结论)时，磁矩保持临界，因而有 $M(t)=0$。

加上[标准柱曲率](../mass/fixed.md#同一片的全对齐预测迫使可见磁谱底有原子)时，(2) 还使每个正剂量的连续单磁场在真实质量 $\mu(t)$ 上有原子。这里仅需当温一处的接线界，故也适用[稀疏选列](dose.md#共同选列)所保留的标志。没有证明质量壳孤立。

## 全半径的真实剂量模

令 $s=\lceil1/m(\beta)\rceil$，$m\le1$。用[任意远层与当温二荷 (3)](residue.md#结论)再把盒和增至临界，
$$
   0\le\mu_R'(t)\lesssim
      \frac{R\sqrt{sY_s}}{\Gamma_R}
          =\sqrt{\frac{s}{R}\frac{Y_s}{Y_R}}
                   \qquad\text{几乎处处}.
$$
当 $\mu_R\le1$，用[远半径上界 (4)](warm.md#六面与步数) $Y_s\lesssim(s/R)Y_R$，得 $\mu_R'\lesssim1/\mu_R$。当 $\mu_R\ge1$，直接用 $Y_s\le Y_R$ 得 $\mu_R'\lesssim1/\sqrt{\mu_R}$。先在离开零端的段上积分，由[原格质量的局部绝对连续性](../mass/inversion.md#先积分再取指数率)及 $\mu_R(0)=0$ 取回零端，证明 (1)。

## 只要随后还能跨过一个质量段

先给不需复返的一般推论。取同一格距列及两个真实剂量 $0\le t<T$，沿此列假设
$$
              \mu_R(t)\to u>0,\qquad
                 \liminf_R\mu_R(T)>u .
$$
则在 $t$ 的**每份**连续单磁聚点，按临界 $X_R$ 单位都有非零分离见证，且 $M(t)=u$。

记 $a_R(z)=a(B_R(z))$，对所有 $t\le z\le T$，有
$$
            X_{B_R(z)}(R)=\sum_{Q_R}G_{B_R(z)}(x)
                            \gtrsim_T X_R .                         \tag{3}
$$
这是[全半径升温保正 (2)](warm.md#全部半径的窗口)用于同盒一荷平方。具体在半径 $R/2$ 用均匀窗，临界配对的分子至少为 $c R^3 X_{\lfloor R/4\rfloor}\gtrsim R^3 X_R$，由固定倍率盒和比较。实际温度的分子至多 $C R^3 X_{B_R(z)}(R)$。因此无须假设热态一开始就有宏观二阶矩。

任取 $u<v<\liminf_R\mu_R(T)$。到 $\mu_R$ 首次达到 $v$ 为止，由[保留原子权的微分界 (2)](residue.md#结论)、(3) 及当温 $Y$ 不超过临界值，
$$
           \mu_R'(z)\lesssim_{T,v} R a_R(z)/X_R .
$$
在这段积分，故存在 $z_R\in[t,T]$，$\mu_R(z_R)\le v$，满足
$$
        R a_R(z_R)/X_R\ge c_{T,v}\,(v-u)/(T-t)>0                   \tag{4}
$$
对足够大 $R$ 成立。$c_{T,v}$ 在 $v$ 的有界段可共用。由 Ginibre，$t$ 的全部层和至少是 $z_R$ 的层和。于是在任何固定 $\ell>0$ 有
$$
       \frac{R H_{\lfloor\ell R\rfloor}(B_R(t))}{X_R}
                      \ge c_{T,v}\frac{v-u}{T-t}\,e^{-v\ell}.
$$
在所选磁聚点上由[连续层谱 (4)](../mass/limit.md#一个二阶矩与一个层谱检验)得到
$$
       \int \frac E2 e^{-\ell E}\,d\sigma_t(E)
                     \ge c_{T,v}\frac{v-u}{T-t}\,e^{-v\ell}.        \tag{5}
$$
这是先取格距极限，随后才送 $\ell\to\infty$。故分离可见且 $M(t)\le v$，让 $v\downarrow u$，结合谱底下界即得相等。该论证采用[稍高质量段](../mass/pole.md#每个参数处的可见质量)的办法，所需输入已由真二荷微分代价给出。它不要求目标剂量的右邻域立刻发生严格质量增加，允许在 $[t,T]$ 内有平台。

特别地，任意按质量调温的列 $Rm(\beta_R)\to u>0$，若对某个 $v>u$ 及其唯一逆温 $\beta_R(v)$ 有
$$
                       \sup_R\Gamma_R(\beta_\chi-\beta_R(v))<\infty ,
$$
则有同一识别及分离见证。可把 $t,T$ 换成有界移动剂量，直接取第二个质量端点。这是固定质量的原格充分条件，尚未证明该上界对任意列成立。

## 复返和端点

在共同复返列上，若有某个剂量的缩放质量有正上极限，则[真实质量二分 (1)](onset.md#共同列上的二分)给全部 $t>0$ 的上下极限严格正，且在无穷端下极限趋于无穷。固定 $t$，取 $\mu_R(t)$ 的任意聚点 $u$，再取 $T$ 大使 $\liminf\mu_R(T)>u$。上节证明 $u=M(t)$，而单磁二点极限已在原列确定。故所有聚点相同。由 (1) 即有哪怕包含零端时的一致收敛，临界可见质量为零直接用临界轴值的远端幂律。返回两端指数如所引页。

若 $\mu$ 在某个正 $t$ 有正的右上差商极限，用 $T\downarrow t$ 和 $v=(\mu(T)+\mu(t))/2$ 代入 (5)，可得
$$
            \frac{\mu(t)}2\,\sigma_t(\{\mu(t)\})
               \ge c_{t,\mu(t)}\limsup_{T\downarrow t}
                         \frac{\mu(T)-\mu(t)}{T-t}.
$$
此处先送 $T$，再送 $\ell$。这部分无须柱界。若再有当温一次接线界，则[同一片的全对齐预测](../mass/fixed.md)在每个正剂量都给原子，亦允许该差商趋零。

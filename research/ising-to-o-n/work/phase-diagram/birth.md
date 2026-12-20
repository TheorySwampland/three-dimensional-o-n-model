# Q1　允许随机增加访问数的变温比较

用[横向访问表](palette.md)的标量模型。以下给出对标量矩的积分比较，在每个点都容许新增无界多个访问。设 $0<t<\theta\le T$，$K=6T$，$C=\cosh K$，$\epsilon=3/(2C^3)$。给定任意非负整数表 $v$，置
$$
       D_i=N+2v_i,\qquad b_i=(D_i-1)/2 .
$$
在各点条件独立地抽 $A_i$，其负二项分布由下式规定，
$$
          \mathbb E[z^{A_i}\mid v]
             =\left(\frac{t/\theta}{1-(1-t/\theta)z}\right)^{b_i+\epsilon}
                        \quad(0\le z\le1).
$$

**结论。** 取有限盒全正边界，$S_i=\sqrt t\,x_i$，$g_t(v)$ 为任意单项式 $\prod_i S_i^{n_i}$ 的期望。则
$$
       \boxed{\qquad \mathbb E[g_\theta(v+A)\mid v]\ge g_t(v).\qquad} \tag{1}
$$
特别，在全格有 $\sqrt\theta\,\mathbb E[M_i(\theta,v+A)\mid v]\ge
\sqrt t\,M_i(t,v)$。此处比较的是抽样之后归一化期望的平均。

## 一　固定本点绝对值

在盒内各点暂用不同的 $t_i\le T$，内边指数为 $\sum S_iS_j$，跨边先用固定的外部 $S_j=\sqrt t$。写 $g$ 为上述矩，
$\delta_i g=g(v)-g(v+\mathbf1_i)$。证明
$$
           \partial_{\log t_i}g\ge (b_i+\epsilon)\delta_i g\ge0 .     \tag{2}
$$
固定一点，略去下标，令 $U=x_i^2$，其先验 $\nu_0$ 为 $\mathrm{Beta}(1/2,b)$。固定 $U=u$，将配分除以去掉本点相接边的配分得 $W(u)$，写 $F(u)$ 为条件矩。由于对本点符号求和，
$$
   W(u)=\mathbb E_{\rm rest}\cosh(H\sqrt u),\qquad
       H=\sqrt{t_i}\sum_{j\sim i}S_j,\qquad 1\le W\le C .
$$
于是 $U$ 的后验 $\nu$ 正比于 $W\nu_0$。$W$ 是非负系数幂级数，且
$$
                   W^2 F'=F_0'
$$
也是非负系数幂级数，取 $F_0(0)=0$。后者可在 $z=\sqrt u$ 下求导。观测显含 $z$ 的项由普通单项式正性，条件权的导数项乘配分平方后由双副本和、差变量展开给出非负系数，见[方差比较](variance.md)第一节。这里本点用符号先验，其余点仍用对称标量先验。$W,F$ 关于 $z$ 均为偶函数，故除以 $2z$ 仍是 $u$ 的普通幂级数。

## 二　变温导数和一次升维的比值

令 $\mu=\mathbb E_\nu U$，$a=b-1$。先设 $b>1$。在 $S_i$ 变量中微分缩放先验，支撑端点密度为零，得到
$$
      L=\partial_{\log t_i}g=a\operatorname{Cov}_\nu(F,U/(1-U)),
         \qquad
      \delta_i g=\operatorname{Cov}_\nu(F,U)/(1-\mu).
$$
后式是把单点权乘 $1-U$。若 $F$ 常数则 (2) 已得，否则 $\delta_i g>0$。用 $W$ 的展开，将 $\nu$ 写成 $\mathrm{Beta}(z,b)$ 的正混合，其中 $z=k+1/2$，$k$ 为非负整数。混合期望满足
$$
      a\mathbb E_\nu[U/(1-U)]=\mathbb E z,\qquad
             \mu=\mathbb E[z/(z+b)] .
$$
令 $Q$ 为在 $(u,v)$ 上将 $\nu\otimes\nu$ 乘 $(u-v)(F(u)-F(v))$ 后归一化的概率。展开两个协方差，有
$$
    \frac{L}{\delta_i g}
       =\frac{(1-\mu)\mathbb E z}{\mu}
         +\frac{a(1-\mu)}{\mu}
              \mathbb E_Q\frac{uv}{(1-u)(1-v)} .                    \tag{3}
$$
具体地，从 $L$ 减去 $(\mathbb E z/\mu)\operatorname{Cov}_\nu(F,U)$，余下是 $a/\mu$ 乘
$\mu\,\mathbb E_\nu[FU/(1-U)]-\mathbb E_\nu[FU]\mathbb E_\nu[U/(1-U)]$，对称化即给第二项。第一项由 $z/(z+b)$ 的凹性至少为 $b$。

第二项可与 $W=1,F=F_0$ 的表达式比较。由 $1\le W\le C$，
$(1-\mu)/\mu$ 至少为先验对应比值的 $1/C$。对 $u>v$，由 $W$ 非降，
$$
  C^{-1}(F_0(u)-F_0(v))\le W(u)W(v)(F(u)-F(v))
                           \le C(F_0(u)-F_0(v)).
$$
事实上在 $[v,u]$ 上积分 $F_0'(w)W(u)W(v)/W(w)^2$ 即可。归一化 $Q$ 再损失至多 $C^2$ 倍。故 (3) 第二项至少为先验和 $F_0$ 对应值的 $1/C^3$。

在先验下对 $F_0(u)=u^k,\ k\ge1$，由 Beta 矩直接得
$$
     a\operatorname{Cov}(U^k,U/(1-U))=k\,\mathbb E U^k,\qquad
     \operatorname{Cov}(U^k,U)/(1-\mathbb E U)
                  =\frac{k}{b+1/2+k}\mathbb E U^k .
$$
两者之比为 $b+1/2+k$，而第一项恰为 $b$，所以第二项至少 $3/2$。非负幂级数按分母加权平均也成立，得到 (2)。$b=1$ 时用 $b\downarrow1$，在原 $x_i$ 变量中导数只作用于缩放的单项式和边指数，故连续，无须在 $S_i$ 变量中忽略非零的端点密度。

## 三　积分与实际两温度

沿 $s=\log(t'/t)$ 让每个内点同时取 $t'=te^s$，独立地在第 $i$ 点以当前速率 $b_i+\epsilon$ 将访问表加一。每次跳后该点速率增一。这是线性纯生过程，有限时间内无爆炸，新增数的生成函数为
$[e^{-s}/(1-(1-e^{-s})z)]^{b_i(0)+\epsilon}$，代入前向方程即得。期望沿时间的导数为
$$
      \mathbb E\sum_i\left(\partial_{\log t_i}g
                                   -(b_i+\epsilon)\delta_i g\right)\ge0 .
$$
有限盒的矩和显式导数有界，跳率在有限时间内的期望可积。终点把外部 $S_j$ 再提高到 $\sqrt\theta$，由 Griffiths 得 (1)。增大盒用有界收敛得到全格结论。

取实际有序 $\beta<\theta$，从 $v=v_\beta(0)$ 开始，令 $t=(\beta+\theta)/2$，取上述新增数。若能与目标 $v'=v_\theta(1)$ 耦合使 $v'\le v+A$，则由 (1)、[固定表的临界点](palette.md)式 (2) 和单调性得
$$
             m_\theta\ge c_{N,J}(\theta-\beta)m_\beta
$$
（参数在正紧区间 $J$ 中）。等价地，对此充分条件，只要从 $v'$ 到 $v+A$ 有通常的随机支配。它并不要求 $v'_i-v_i$ 逐点被小常数控制。

还可不用整体支配。对两表在有限盒的任何耦合，把从 $v_i$ 到 $v'_i$ 的每个单位变化安排在独立均匀的 $[0,1]$ 时刻，所得中间表为 $w_s$。全体内点取 $t_s=t(\theta/t)^s$。在给定中间表时记
$$
    r_i(s,w_s)=\log(\theta/t)\left(\frac{N+2w_{s,i}-1}{2}+\epsilon\right)
          -\frac{\mathbb E[(v'_i-w_{s,i})_+\mid w_s]}{1-s}.
$$
未发生的各变化在剩余区间仍是均匀的，向下跳对磁化只有正贡献。由 (2) 有
$$
   \frac d{ds}\mathbb E g_{t_s}(w_s)
                  \ge\mathbb E\sum_i r_i(s,w_s)\,\delta_i g_{t_s}(w_s)
$$
几乎处处成立。期望跳数有限即足以积分，外边界沿途可保持 $\sqrt t$。所以只需右端积分非负，甚至沿增大的盒有下极限非负即可用于中心磁化。这里没有证明真实横向表满足上述任一比较。

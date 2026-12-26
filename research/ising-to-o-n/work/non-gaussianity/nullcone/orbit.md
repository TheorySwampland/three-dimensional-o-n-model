# 在任意两枚弱端的整桥后读任意磁窗

**研究推导，待复核。** [逐点停报的反平均值界](../onset/clock.md)给两侧响应之比相近的一层支付磁能量。不同层的两根标记腿在四标签比较中可以选择较小的交叉项，故能按层差求和。这样不必把两枚真端和探针放大到同一枚窗，也不出现原桥质量的对数。

## 有横向平面的有限图

取有限零场铁磁球面，固定整数 $N\ge3$，允许任意平方半径表，自旋向量按 $\sqrt2s$ 计并乘实际半径。沿 $X$ 轴允许非负实场 $p$，正交的 $Y,Z$ 轴留空。写
$$
       K_p(w,f)=\langle Y_wY_f\rangle_p,\qquad
       R_p(w,f;u,v)=\int K_{p,*}(u,v)\,d\mu^p_{w,f}.
$$
$\mu^p$ 是[带实场的标记桥](../schur/triangle.md#有限图)，末图扣去桥的实际时间，实场仍按同一列系数作用于剩余自旋。$w,f,u,v$ 都为任意非负窗。$R_p$ 指两条指定的普通桥，不接场腿。用 $V=K_0$。有绝对常数 $C$ 使
$$
   \boxed{\quad R_p(w,f;u,u)\le C K_p(w,f)K_p(u,u) .\quad}          \tag{1}
$$
特别在零场，以 $\mathbb E_{wf}$ 表按 $V(w,f)>0$ 归一的任意普通桥，$V_*$ 为读完后的二点。令 $P_*(t)=\langle e^{tX_u}\rangle_*$。有
$$
 \boxed{\begin{aligned}
       \mathbb E_{wf} P_*(t)&\le e^{Ct^2 V(u,u)},\\
       \Pr_{wf}\{V_*(u,u)\ge s V(u,u)\}
                             &\le 2 e^{-c s}\qquad(s\ge0,\ V(u,u)>0).
 \end{aligned}}                                                       \tag{2}
$$
任一端对探针的响应都无需下界。这个尾界直接用于末图，不在这里把末图换成任意前缀。

## 一层的交叉项

省去 $p$，暂设各半径与所需的响应均正，最终由连续性放开。按
$$
 r_i=K(w,i),\qquad l_i=K(f,i),\qquad
 E_j=\{i:2^j\le r_i/l_i<2^{j+1}\},\qquad u_j=u\mathbf1_{E_j}
$$
分层，$j$ 走遍整数，$d_j^2=K(u_j,u_j)$。在 $E_j$ 上用[反平均值界 (1)](../onset/clock.md#逐点停报给出无平方和代价的反平均值界)，停报速率取 $u(i)/l_i$，得
$$
    K(w,f)\gtrsim
       \frac{K(w,u_j)^2}
          {\sum_{i,m\in E_j}u(i)u(m)(r_i/l_i)K(i,m)}
       \ge \frac{K(w,u_j)^2}{2^{j+1}d_j^2}.
$$
此处现有的场在 $X$ 轴。所引证明改为逐点报告 $Y$，空轴用 $Z$，无需初始 $X$ 场为零。确实在报告以前 $Y,Z$ 有相同二点且均值为零。给定已读值后，作用多了 $Y$ 的线性项与非正平方项，$Z$ 保持反号对称。因[实锥比较](../../continuity/last-axis.md#锥方向的实-rayleigh-比较)允许 $Z$ 以外任意实场，该证明 (3) 的三阶判别式仍适用。$Z$ 二点仍为非负鞅，故逐点停法与证明 (4)–(6) 不变。

因此对 $j\le k$ 有
$$
    K(w,u_j)K(f,u_k)
            \lesssim 2^{-(k-j)/2}\,K(w,f)d_jd_k .                  \tag{3}
$$
只需用 $K(f,u_k)\le 2^{-k}K(w,u_k)$。这一步只估计较小的交叉方向。

## 分开两根标记腿

在 $Y,Z$ 两空轴上令 $z=(Y+\mathrm i Z)/\sqrt2$。保留两条指定桥时，可以令它们分别连接 $+w,-f$ 与 $+u_k,-u_j$。放开配法得
$$
 \begin{aligned}
  R_p(w,f;u_j,u_k)
     &\le\langle z_w z_{u_k}\bar z_f\bar z_{u_j}\rangle_p\\
     &\le 2 K(w,f)K(u_j,u_k)+2 K(w,u_j)K(f,u_k).
 \end{aligned}                                                       \tag{4}
$$
第一行也可直接展开，荷腿与 $X$ 场不能收缩，所加的另一种配法质量非负。第二行用[四标签三角 (1)](../../large-charge/labelexchange.md#三角不等式)。为明确含场时的前提，可在[两个独立荷源的稳定多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)中保留平面外的 $X$ 实场。固定四枚正负荷变量，各自只留一次及常数项，这一步用等权极化后只留一份变量再恢复倍率。将两枚负变量反演并各乘该变量，所得为实稳定的二次齐次式，故与四标签证明相同。也可先取单点再按正权加总。

将 (4) 在 $j\le k$ 求和，用 (3) 和
$$
        \sum_{j\le k}2^{-(k-j)/2}d_j d_k
                      \lesssim\sum_j d_j^2\le K(u,u)
$$
即得 (1)。不能将两层先合并到 $u$ 后才选择交叉方向。

## 改变纵场

对任意 $p$ 及 $t\ge0$，有
$$
 \left.\frac d{ds}K_{p+su}(w,f)\right|_{s=0}
         =R_p(w,f;u,p)-K_p(w,f)K_p(u,p).
$$
在标记桥余图和初图中各微分配分，$X_u$ 腿只能接一根原有的场端，见[标记核的三阶式 (3)](../schur/gram.md#场张满后的检验)。在 $p=tu$ 上，由 (1) 及非负性，
$$
  \left|\frac d{dt}\log K_{tu}(w,f)\right|
                  \lesssim t K_{tu}(u,u)\le t V(u,u).
$$
末步用整体转角 $K_{tu}(u,u)=\langle X_u\rangle_{tu}/t$ 和零场单窗的[负根乘积](../spur/field.md#一侧荷源)。因
$$
       \mathbb E_{wf}P_*(t)=
         \frac{K_{tu}(w,f)}{V(w,f)}\langle e^{t X_u}\rangle,
$$
积分及初图根乘积给 (2) 首行，负 $t$ 用对称。每份末图上 $P_*(t)\ge\cosh(t\sqrt{V_*(u,u)})$，按偶次矩 Jensen 即可。取 $t$ 为 $\sqrt{s/V(u,u)}$ 的小常数倍，得 (2) 次行。

在 (2) 中可取任意固定数量的共表桥作初始两端的附加条件，只要先读完它们，将读完后的图当作初图并重新计算 $V(u,u)$，再按该图的普通桥归一。这里不将附加桥后改变的 $V(u,u)$ 直接替回最初值。

# 任意整数荷的穿面净流耦合

**有限图定理，研究推导待复核。** 零场铁磁 XY，图由两个互为镜像的有限半图组成，记为 $L,\vartheta L$，无固定顶点。跨接边只在 $v,\vartheta v$ 之间，$v\in S\subset L$，强度 $b_v>0$。其余边强关于反射相同，允许缺边。适用于最近邻格点的一张坐标半整面。

取中性整数荷 $P$，用 $C(P)=\langle e^{\mathrm i(P,\theta)}\rangle$，假设 $C(P)>0$。以 $\mathbb Q_P$ 表[物理有向重数](seam.md)的概率律，逐点流出减流入等于 $P$。对每条跨接边，$I_v$ 是从 $v$ 到 $\vartheta v$ 的净流，取有向重数差。置
$$
              q_u=P_u-P_{\vartheta u}\quad(u\in L),\qquad
                  B_\pm=\sum_{u\in L}(\pm q_u)_+ .
$$

## 结论

存在 $\mathbb Q_P$ 和 $\mathbb Q_{-P}$ 的穿面净流 $I^+,I^-$ 的耦合，使逐样本
$$
   \boxed{\qquad
        \sum_{v\in S}( I^+_v-I^-_v)_+\le B_+,\qquad
        \sum_{v\in S}(-I^+_v+I^-_v)_+\le B_- .
          \qquad}                                                   \tag{1}
$$
因此
$$
    \boxed{\quad
           \sum_{v\in S}\left|E_{\mathbb Q_P} I_v\right|
                       \le \tfrac12\sum_{u\in L}|P_u-P_{\vartheta u}|
                       \le \tfrac12\sum_u |P_u| .
         \quad}                                                      \tag{2}
$$
若 $q\ge0$，则耦合中 $I^+\ge I^-$ 逐边成立，故每条过面边上 $E_{\mathbb Q_P} I_v\ge0$。其整面和恰为 $\sum_{u\in L}P_u$。特别 $P=m(x-y)$、$x\in L,y\in\vartheta L,\ m\ge1$ 时，每处非负，和为 $m$。这允许两枚端腿各有任意正整数重数。

更一般地，若 $F$ 是整个整数穿面表上关于 $\ell^1$ 距离的 $L_F$-Lipschitz 奇函数，则
$$
                        |E_{\mathbb Q_P}F(I)|
                              \le \tfrac12 L_F(B_++B_-).
$$
这些结论不是对每条边先取绝对值再作期望。特别没有给无源下角流方差的上界。

## 每枚跨接边的一对端头

只保留所要耦合的净流。用形式变量 $t_v$ 标记 $I_v$，将两侧的顶点角写成 $\gamma_u+\delta_u,\gamma_u-\delta_u$，独立 Haar 先验不变。令 $p_u=P_u+P_{\vartheta u}$，有源项为 $\exp(\mathrm i(p\cdot\gamma+q\cdot\delta))$。半图内边 $uw$ 连同镜像给
$$
   \exp(2J_{uw}\cos(\gamma_u-\gamma_w)\cos(\delta_u-\delta_w)).
$$
按指数展开为有标号的边副本，每个副本有两套独立方向 $\eta,\alpha$，分别用于 $\gamma,\delta$。使用从 $u$ 向 $w$ 的箭头贡献 $e^{-\mathrm i(\delta_u-\delta_w)}$ 的约定。每个副本的权为 $J_{uw}/2$，每条底边另除以重数阶乘。

跨接边若只展开成原来的正反箭头，其在 $\delta$ 上有二重荷。改用下式，仍然逐项保留 $I_v$ 的生成函数，
$$
 \begin{aligned}
 e^{(b_v/2)(t_v e^{-2\mathrm i\delta_v}
                         +t_v^{-1}e^{2\mathrm i\delta_v})}
 &=e^{-b_v}
      \sum_{m\ge0}\frac{(b_v/2)^m}{m!}
       \big(t_v^{1/2}e^{-\mathrm i\delta_v}
                         +t_v^{-1/2}e^{\mathrm i\delta_v}\big)^{2m}.
 \end{aligned}                                                       \tag{3}
$$
因此在 $v$ 取得 $2m$ 个有标号的面端头，各有符号 $\sigma=\pm1$，贡献 $\sigma/2$ 到 $I_v$。逐点端头数为偶，$I_v$ 仍是整数。(3) 改动了跨接边的总次数，故只在净流上作结论。所有展开在任意固定正 $t_v$ 上绝对收敛，也可在单位圆上按 Fourier 系数读取。

两套方向的约束为
$$
  \operatorname{div}\eta=p,\qquad
  \operatorname{div}\alpha(u)+\sum_{\ell\text{ 在 }u}\sigma_\ell=q_u .
$$
在 $u$ 补 $|q_u|$ 枚有标号的外荷端头，符号均为 $-\operatorname{sgn}q_u$。把 $\alpha$ 的流出半边记正、流入半边记负，连同两种端头在各点均匀配对正负。配对分母为每点半度的阶乘之积，只依赖无向重数和端头数。给定这些重数、$\eta$ 方向和无向配对后，剩下的是闭圈以及端头之间的段。一段的两端符号必相反。无外荷端头的每一段有两个独立公平的选向，闭圈亦然。有外荷端头的段则已定向。

## 保持所有面到面段

令 $D_v$ 是在 $v$ 的面端头中与外荷相连者的符号和。令 $\mathcal A$ 为两端都是面端头的段，按任一固定规则排列每段的两端 $v(a),w(a)$，包括同点段。以 $\mathbf e_v$ 表面表的坐标单位向量。给定上节的无向资料和 $\eta$，可写
$$
    I=\frac D2+\frac12\sum_{a\in\mathcal A}
        \epsilon_a(\mathbf e_{v(a)}-\mathbf e_{w(a)}),              \tag{4}
$$
其中 $\epsilon_a$ 是独立公平符号。$D$ 在这些条件下已固定，每枚与面相连的外荷只在一处贡献其原荷符号。因此 $\sum_v(\pm D_v)_+\le B_\pm$。

把所有与外荷相连的段连同其端头同时反向，保留闭圈、$\mathcal A$ 的方向和 $\eta$。这是从 $(p,q)$ 至 $(p,-q)$ 的保权双射，后者对应 $\vartheta P$。几何反射再反转原图箭头把 $\vartheta P$ 送到 $-P$，保持各跨接边的净流。因此取 (4) 及其把 $D$ 换成 $-D$ 的式子即为所求耦合，$I^+-I^-=D$，得到 (1)。若需两侧的全部物理有向重数，再各自按给定净流的原条件律补齐即可。

原图全部箭头反向给 $I^-\overset{\rm law}=-I^+$。取期望即有 $2E_{\mathbb Q_P}I=E D$，得到 (2) 及所述奇函数界。整面和由 $L$ 上散度求和逐样本给出。特别当 $q\ge0$ 时，所有外荷都连到面上，$D$ 是恰有 $B_+$ 个单位的非负整数表。

## 全格自由态

固定一张坐标半整面和一份有限支撑中性荷表，在对称自由盒中作上述耦合。由[局部有向次数的极限](../../xy-threshold/order.md#一条开迹给出的局部耦合)，两边所有有限表的边缘均有极限。取共同的对角子列，(1) 在任意有限子表上保留，再取上确界。(2) 也可直接用逐边期望收敛和 Fatou 得到，逐边期望由删一份标号箭头得到两个固定角荷矩之差除以 $C(P)$。这里仅传递 (1)、(2) 与逐边符号。整面和等于给定净荷在无限图上还需排除质量向平面远处流失。

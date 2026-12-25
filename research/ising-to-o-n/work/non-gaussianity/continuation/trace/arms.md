# 三荷二点的平方行和与普通开迹二访

**研究推导，待复核。** 取[三荷终点商](../modes/edge.md#有限图结论)的有限图、非负窗和记号，允许任意固定整数 $N\ge3$，各点入射耦合之和有统一上界。给定平面外的所有坐标后，真正的三荷二点 $d_{ik}$ 可能大于一荷二点的九次幂。下面表明可以把原计数中一荷二点的十八次幂换成 $d_{ik}^2$，保持同一退火上界。这样可同时使用单副本普通开迹和双副本角开迹对起点数的限制。

## 结论

令 $X,Y,Z$ 为三个坐标乘 $\sqrt2$，$z=(X+\mathrm iZ)/\sqrt2$，$M=X_f$，$F=z_f$，$\mathbb E M^2=1$。在非空点集 $D$ 上 $f_i\ge h>0$。写
$$
 a_i=\mathbb E z_i\bar F,\quad G_{ik}=\mathbb E z_i\bar z_k,\quad
 A=\sum_{i\in D}\mathbb E z_i^3\bar F^3,\qquad
 W=\sum_{i,k\in D} a_i^2 a_k G_{ik}^3.
$$
帽号只给定 $Y$ 的全部读数。置 $T_{ij}=\widehat{z_i^3\bar z_j\bar F^2}$，$Q_{ij}=\tfrac12\widehat{z_i z_j\bar F^2}$。有
$$
 \boxed{\quad
 S:=\mathbb E\sum_{i,j\in D}\frac{T_{ij}^2}{Q_{ij}}
 \ \lesssim\ \frac Ah
 \min\left\{1,\left(\frac{W}{A^2}\right)^{10/151}
           \log^{15/302}\!\left(2+\frac{A^2}{W}\right)\right\}.
 \quad}                                                           \tag{1}
$$
当 $W/A^2\to0$ 时，这改进了原有的 $1/17$ 次幂。代入[两条旋转式 (1)、(2)](../response/bulk.md#有限图)，得到
$$
 1-\frac{\mathbb E M^4}{3}
  \ \gtrsim\ \frac{A^2}{\displaystyle S+
       \sum_{i,k\in D}(G_{ik}^3+a_i a_k G_{ik}^2)} .                  \tag{2}
$$
以下只需证明 (1)。

## 用磁窗权保留三荷二点

在条件圆周上记 $z_i=\lambda_i w_i$，$|w_i|=1$，$\lambda_i>0$ 几乎处处，星号尖括号为此时的角均值。置
$$
   d_{ik}=\langle w_i^3\bar w_k^3\rangle_*,
   \qquad B_i=\sum_{k\in D}d_{ik}^2,\qquad
   L_i^*=\langle z_i^3\bar F^3\rangle_*.
$$
先证
$$
                 \mathbb E\sum_{i\in D} B_i L_i^*\lesssim W .        \tag{3}
$$
记 $\ell_i=\langle w_i^3\bar F^3\rangle_*$，$U_{ik}=\langle w_i^6\bar w_k^3\bar F^3\rangle_*$。将[双角比较](../../elliptic/forecast/gram.md#两份角度)用于 $3i-x-y-l$ 与 $3i-3k$，开方后按 $x,y,l$ 的磁权求和并用 Cauchy，得到
$$
                    d_{ik}^2\ell_i^2\le U_{ik}\ell_k .
$$
这里 $x,y,l$ 中每个点的磁权为 $f_x\lambda_x$ 等。连通图上各 $\ell_i>0$。
将这一式与交换 $i,k$ 的一式分别取 $2/3,1/3$ 次幂再相乘，便有
$$
           d_{ik}^2 L_i^*\le d_{ik}^2\ell_i
                        \le U_{ik}^{2/3}U_{ki}^{1/3}.
$$
如[前稿的两点振幅补足](../modes/edge.md#高次角核与三荷质量同时平均)，条件于其余点的平面外坐标后，两点的报告密度相对于独立球面先验上下有界，且 $U_{ik}$ 逐半径不减。这允许先限制两半径至少为 $1/2$，再补入 $\lambda_i^6\lambda_k^3$。由[带重数的两端](../../discovery/charge.md#带重数的两端)，
$$
  \mathbb E U_{ik}\lesssim
    \mathbb E z_i^6\bar z_k^3\bar F^3
       \lesssim G_{ik}^3 a_i^3 .
$$
对两个方向按刚才的幂用 Hölder，得到 $\mathbb E d_{ik}^2 L_i^*\lesssim G_{ik}^3 a_i^2 a_k$，即 (3)。

## 两种访问与平方行和

在同一张角图上写
$$
 \begin{gathered}
 V=\langle |F|^2\rangle_*,\qquad
 m_i=\langle w_i\bar F\rangle_*,\qquad
 H_{ij}=\langle w_i^2\bar w_j\bar F\rangle_*,\qquad
 Q'_{ij}=\langle w_i w_j\bar F^2\rangle_* ,\\
 t_{ij}=H_{ij}/m_j,\quad
 p_{ij}=m_i\langle w_i\bar w_j\rangle_*/m_j,\quad
 L_{ij}^2=\frac{2V Q'_{ij}}{m_i^3m_j}.
 \end{gathered}
$$
由[双点角矩分组](../angular.md#同组起点的双点矩上界)，$0<t_{ij}\le p_{ij}\le1$，$L_{ij}\ge1$。$t_{ij}$ 是普通开迹的一访概率。记 $T_{ij}^*,Q_{ij}^*$ 为将帽号改成星号尖括号的原量，保留全部半径。由[三荷与二荷比较 (10)](../response/bulk.md#只用一份二荷终点律来支付差值)，
$$
    T_{ij}^*\le 6\lambda_i^2 t_{ij} Q_{ij}^*,\qquad
    Q_{ij}^*=\lambda_i\lambda_j Q'_{ij}/2
                         \lesssim\lambda_j m_i m_j .               \tag{4}
$$
第一步保留 $t_{ij}$，这使得高代价对的两种一访都必须大。

固定 $j$，将 $i\in D$ 按
$$
     t/2<t_{ij}\le t,\quad p/2<p_{ij}\le p,\qquad
     r/2<m_i/\sqrt V\le r,\quad L\le L_{ij}<2L
$$
分组。$t,p,r\le1$，$p\ge t$，$L\ge1$，均只取二的整数次幂。对一组非空的起点集 $E$，有
$$
                \sum_{i\in E}1/B_i\lesssim(M_0+M_1+M_2)^2,          \tag{5}
$$
其中 $\ell=\log(2/t)$ 且
$$
 \begin{split}
 M_0 &= \min(p^{-9},t^{-5}),\\
 M_1 &= \min(p^{-9},L^2\ell p^4t^{-8}),\\
 M_2 &= \min(p^{-9},L^{30/13}\ell^{45/26}t^{-60/13}).
 \end{split}
$$
确实，[普通与双副本合并计数 (5)](../angular.md#计数)的证明在选行权以前已经对支在 $E$ 的**任意**概率表 $\mu$ 给出
$$
 \sum_{i,k}\mu_i\mu_k d_{ik}\gtrsim (M_0+M_1+M_2)^{-1}.
$$
其中 $m_i$ 的分档下端可取 $r\sqrt V/2$。用 Jensen 将左边改成 $d_{ik}^2$，右边相应平方。再用 $2\mu_i\mu_k\le\mu_i^2+\mu_k^2$，取 $\mu_i$ 正比于 $1/B_i$，即得 (5)。

由 (4)，非空组必有 $rL\lesssim1$。因此先求和 $r$ 再求和 $L,p$，得到
$$
 \sum_{i\in D:\ t/2<t_{ij}\le t}\frac{T_{ij}^*}{B_i}
  \ \lesssim\ t\lambda_j m_j \sqrt V
       \sum_{p\ge t,\ L\ge1} L^{-1}\sum_{b=0}^2 M_b^2
  \ \lesssim\ \lambda_j m_j \sqrt V\,t^{-151/10}\ell^{3/4}.         \tag{6}
$$
给出幂次细节。$M_0$ 项的二重和至多为 $Ct^{-10}\ell$。对 $M_1,M_2$，将 $L$ 放宽到所有二进尺度，分别在交点 $p^{-13/2}t^4\ell^{-1/2}$ 和 $p^{-39/10}t^2\ell^{-3/4}$ 两侧求几何级数，结果分别至多
$$
 C p^{-23/2} t^{-4}\ell^{1/2},\qquad
 C p^{-141/10}t^{-2}\ell^{3/4}.
$$
再求和 $p$ 后的主项为 $Ct^{-161/10}\ell^{3/4}$，乘回 $t$ 即为 (6)。

## 合并与三维应用

以 $\sum_t'$ 表示 $D^2$ 内只留 $t/2<t_{ij}\le t$ 的求和。由 $\sum_{j\in D}\lambda_jm_j\le V/h$ 以及条件 Jensen 与原图偶矩界 $\mathbb E V^{3/2}\lesssim1$，有
$$
 \mathbb E\sum_t' T_{ij}^*/B_i
                \lesssim h^{-1}t^{-151/10}\ell^{3/4}.
$$
另一方面，$\sum_j f_j T_{ij}^*=L_i^*$，其中 $j$ 遍及全图，故
$$
      \mathbb E\sum_t' T_{ij}^*\le A/h,\qquad
      \mathbb E\sum_t' B_i T_{ij}^*\lesssim W/h
$$
由 (3) 得到。按 (4) 先提出一个 $t$，然后直接用无权式或对两种行权用 Cauchy，
$$
 \mathbb E\sum_t'\frac{(T_{ij}^*)^2}{Q_{ij}^*}
     \lesssim \frac1h\min\{t A,\ \sqrt W\,t^{-131/20}\ell^{3/8}\}.
$$
取 $\xi=W/A^2$。若 $\xi\ge1$，只用第一项。否则在 $t_0=\xi^{10/151}\log^{15/302}(2+1/\xi)$ 上下分别使用第二、第一项。第二项中的对数可放大到常数乘 $\log(2+1/\xi)$ 的对应幂，再求几何级数即可。最后由条件 Cauchy，$S$ 不超过星号商的期望总和，故得 (1)。

在[前稿的三维情形](../modes/edge.md#三维量级)，取同一周期磁化率阈值、态和单分量方差为一的实心盒窗或光滑非负窗。$D$ 为有正底的内盒，$n=|D|\asymp R^3$。举例仍假定所选半径上 $g_R\asymp R^{-1}$ 及 $A\gtrsim n g_R^{3/2}$。于是 $A\asymp nR^{-3/2}$，$W/A^2\lesssim R^{-3/2}\log(2R)$，$W/A^2\gtrsim R^{-3/2}$ 由对角项和 $a_i\asymp R^{-1/2}$ 即得。(1) 给
$$
       S\lesssim n R^{136/151}\log^{35/302}(2R).
$$
这里在每个固定 $R$ 先对充分大周期图使用估计，常数可统一。将 $S$ 的上界代入 (2) 后只剩原图矩，故可取热力学极限。由于 (2) 分母中的另一项是 $O(n\log(2R))$，得到
$$
                1-\nu M^4/3\gtrsim
                          R^{-136/151}\log^{-35/302}(2R).
$$
这仍允许亏损趋零。在二荷也有同尺度下界且有相应纪录时，[连续报告的二荷估计](../crossing/tail.md#结论)仍更强。此处还没有从原图保证所需的三荷总质量下界。

## 哪些二荷数据能保证三荷总质量

同一有限图上记 $I_i=\mathbb E z_i^2\bar F^2$，$L_i=\mathbb E z_i^3\bar F^3$。这里 $L_i$ 与分组参数 $L_{ij}$ 无关。有
$$
   \boxed{\qquad
       L_i\ge \frac{3 I_i}{a_i}\,(I_i-a_i^2)_+ .
   \qquad}                                                         \tag{7}
$$
因此在上述 $g_R\asymp R^{-1}$ 例子中，只要固定正比例的内盒点上 $I_i/a_i^2\ge1+\epsilon$，$\epsilon>0$ 固定，就可去掉三荷总质量的另设条件。这条二荷假设本身尚未证得。

为证 (7)，由[单侧荷源的非负系数逼近](../../discovery/charge.md#带重数的两端)，
$$
 D_i(x)=\mathbb E\exp(xz_i+\bar F)
$$
在复紧集上一致地由实根非负系数多项式逼近。用零次项归一，每个充分远的逼近可写为 $\prod_j(1+\lambda_j x)$，$\lambda_j\ge0$。记 $a=\sum_j\lambda_j,\ b_m=\sum_j\lambda_j^m$。总荷平衡给出逼近的前三阶导数在零点分别满足
$$
      a\to a_i,\qquad
      a^2-b_2\to I_i/2,\qquad
      a^3-3ab_2+2b_3\to L_i/6 .
$$
用 $ab_3\ge b_2^2$ 代入第三式即得 (7)。

低于此门槛时还有必要条件。对每个逼近按降序排列 $\lambda_j/a$，不足两项则补零。令 $\theta_i$ 为前两项以外总质量的任何聚点，则
$$
                3 a_i I_i\,\theta_i\le L_i
                     \le 18 a_i^3 \theta_i .                        \tag{8}
$$
实际上按表 $\lambda_j/a$ 独立抽三次。前两次互异的概率是 $(a^2-b_2)/a^2$，三次互异的概率是 $(a^3-3ab_2+2b_3)/a^3$。前两次互异时，第三次与前两次都不同的条件概率至少为两最大项以外的总质量。另一方面三次互异必有一次抽到两最大项以外。取极限即得 (8)，不必指定零点子列的唯一性。因而若某列根点上 $I_i/a_i^2$ 有正底，则 $L_i/a_i^3\to0$ 恰要求相应零点权集中到前两项。这没有排除两项集中的情形。

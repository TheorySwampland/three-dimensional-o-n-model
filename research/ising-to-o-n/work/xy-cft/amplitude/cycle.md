# 二荷窗的交替环上界与无条件的温度区间

**研究推导，待复核。** 对一张真二荷表，只从同一符号的中心逐个取走两条普通腿，保留一次完整的双荷三点核。两种中心各有两个端口，所得图是交替环的并。这给出一个在原点具有准确二次系数的行列式上界。结合[二荷三点的相对幂次](../drift/cone.md#全部方向和全部远腿的相对幂降)，可在[每个前缀中的增长纪录](../drift/record.md#全部前缀)上取得[固定端二荷及降温](double.md#固定边界与温度区间)所需的半径幂，不需要非零全格距极限。

## 有限图行列式

在任意有限铁磁自由 XY 图的零场律下取非负权 $f$，定义
$$
 \begin{aligned}
    F&=\sum_x f_x z_x^2,\qquad z_x=e^{\mathrm i\theta_x},\\
    G(i,j)&=\langle z_i\bar z_j\rangle,\qquad
    H_{ij}(x)=\langle z_x^2\bar z_i\bar z_j\rangle,\\
    B_{ij}&=\sqrt{f_i f_j}\sum_x f_x H_{ij}(x),\qquad
    D_{ij}=\sqrt{f_i f_j}G(i,j).
 \end{aligned}
$$
矩阵 $B$ 是实对称非负元矩阵，不需半正定。写
$$
       \sigma^2=\langle |F|^2\rangle=\operatorname{Tr}B,\qquad
       S^2=\operatorname{Tr} B^2,\qquad b=\|B\|_{\rm op} .
$$
有逐系数不等式
$$
 \boxed{\quad
    \big\langle e^{t\,\operatorname{Re} F}\big\rangle
       \ \le_{\rm coeff}\ \det(I-t^2 B/2)^{-1/2}.
 \quad}                                                               \tag{1}
$$
右侧取原点值为一的分支，因而 $0\le t^2 b<2$ 时也有数值上界。进一步有
$$
  \boxed{\begin{aligned}
    \log\big\langle e^{t\,\operatorname{Re} F}\big\rangle
        &\le \tfrac14 t^2\sigma^2+
                        \frac{t^4 S^2}{16(1-t^2b/2)},\\
       \|F\|_{2p}&\le C\left(\sqrt p\,\sigma+
                        p^{3/4}\sqrt S+p\sqrt b\right)\quad(p\ge1),\\
                    S&\le\sqrt2\,\sigma\|D\|_{\rm op}.
 \end{aligned}}                                                       \tag{2}
$$
允许在矩上界左侧用复权，右侧以其模定义全部读数。

展开 $\langle |F|^{2p}\rangle$。有 $p$ 枚正双荷和 $p$ 枚负双荷。两类中心分别编号，每个中心再有两枚标号腿。按[普通配对的双流切换](../../loop/overlap.md#极点以内)，对第一枚正中心 $x$ 同时取出两条搭档。若其两伙伴是不同标号负腿 $i,j$，按**无序对**取此事件，将到达这两腿的两条迹在配对方向同时反转。输出中第一份去掉 $2x-i-j$，真空份变成这组荷。给定两伙伴标号后，输出沿两条迹反转即唯一恢复原配置，因而所选无序对的贡献至多是 $H_{ij}(x)$ 乘余下标签的物理矩。伙伴允许在同一位置，路径允许在同点直接连接。对剩余矩另加真空，从下一正中心反复做即可。

最终每个正中心分得一个负腿无序对。把该正中心和伙伴所属的两个负中心各连一边，就得到二正则二分多重图。位置按 $f$ 求和，一个含 $k$ 枚正中心和 $k$ 枚负中心的环贡献 $\operatorname{Tr}B^k$，包括 $k=1$ 的平行边环。对指定的这两组标号，$k\ge2$ 时交替环有 $(k!)^2/(2k)$ 种，每个负中心另有两种腿分配。$k=1$ 时只有一项，仍符合总数 $2^k(k!)^2/(2k)$。由不交环的指数公式，
$$
 \sum_{p\ge0}\frac{(t^2/4)^p}{(p!)^2}\langle |F|^{2p}\rangle
 \ \le_{\rm coeff}\
 \exp\left(\sum_{k\ge1}\frac{(t^2/2)^k}{2k}\operatorname{Tr}B^k\right).
$$
左侧用整体转角即为 (1) 左侧，右侧取行列式得到 (1)。

对 $k\ge2$ 有 $0\le\operatorname{Tr}B^k\le S^2 b^{k-2}$，直接给对数上界。取 $t$ 为
$\min\{\sqrt p/\sigma,p^{1/4}/\sqrt S,1/\sqrt b\}$ 的小常数倍，右侧至多 $Cp$。由非负系数和 $(p!)^{1/p}\le p$ 得矩上界，非整数向上取整，分母为零时忽略对应参数。最后，$B$ 是 $F$ 与各个向量 $\sqrt{f_i f_j}z_i z_j$ 的内积表。后者的 Gram 矩阵逐项非负，由[复 Wick (2)](../../loop/overlap.md#极点以内)逐项不超过 $D\otimes D$ 及其列置换之和，算子范数至多 $2\|D\|_{\rm op}^2$。这给出 (2) 末式。

## 三维临界尺度

以下取 $\beta_\chi$ 的三维自由极限，$Q_R=[-R,R]^3$，$G(x)=G(0,x)$，$X_R=\sum_{Q_R}G$，$A_R=X_R/R^3$，$Y_R=\sum_{x\in Q_R}\langle z_x^2\bar z_0^2\rangle$。取支于 $Q_R$、逐点至多 $C_0/R^3$ 的 $f$。在所有尺度和所有允许的有限自由子图上，
$$
    \boxed{\qquad
         b\le C R^{-\epsilon} A_R^2,\qquad
         S\le C A_R \sqrt{Y_R/R^3}
    \qquad}                                                          \tag{3}
$$
对某个 $\epsilon>0$ 成立。第二式由 (2) 及 $\|D\|_{\rm op}\le C A_R$，$\sigma^2\le C Y_R/R^3$ 得到。这里使用普通盒和及二荷盒和的固定倍率上界，见[两种位置比较](../../large-charge/hardycharge.md#选点)。对子图先由 Ginibre 增边，所有需要的非负矩均可由全格上界。对第一式，用[双荷三点的相对幂降](../drift/cone.md#全部方向和全部远腿的相对幂降)，取 $\tau>0$，
$$
 H_{ij}(x)\le C G(i-x)G(j-x)
             [(1+|i-x|)^{-\tau}+(1+|j-x|)^{-\tau}].
$$
小于 $R^{1/4}$ 的距离只付 $X_{\lceil R^{1/4}\rceil}\le C R^{1/2}$，整盒有 $X_R\ge c R$，其余距离直接有幂次节省。因此
$$
   \sup_{i\in Q_R}\sum_{x\in Q_R}f_x G(i-x)(1+|i-x|)^{-\tau}
                                      \le C R^{-\epsilon} A_R .
$$
对 $B$ 用权 $\sqrt f$ 的 Schur 检验，依次对 $j,x$ 求和，零权先删去，即得 (3)。

特别，若在一个半径 $R$ 有
$$
    X_l/X_R\le C_1 (l/R)^{3/2+\delta}
                      \quad(1\le l\le R),\qquad \delta>0,             \tag{4}
$$
则 $Y_R/R^3\le C R^{-\epsilon'}A_R^2$，因为[真二荷幂降](../drift/power.md#结论)在半径 $l$ 的二进壳上给出 $C l^{-\tau'}A_l^2$，缩小 $\tau'$ 到小于 $2\delta$ 后求和即可。于是
$$
       \boxed{\qquad
           \left\|\sum f_x z_x^2\right\|_{2p}
                       \le C p\,R^{-\epsilon_0} A_R\quad(p\ge1).
       \qquad}                                                       \tag{5}
$$
这里和下文 $\epsilon_0>0$ 可统一缩小。由[全部前缀中的增长纪录 (3)](../drift/record.md#全部前缀)，对适当固定 $\delta,c>0$，每个大 $L$ 都在 $[L^c,L]$ 至少有一枚 (4) 的半径。未用全格距极限。

## 固定端读数

记 $U_k,\mathcal T_r$ 如[固定边界](double.md#固定边界与温度区间)。取 $k=\lfloor R/4\rfloor$，$r=\lfloor k/8\rfloor$。用该文的密度比较、(2) 和 (3)，取 $p=\lceil 1+\mathcal T_r\rceil$，得对**所有**大半径
$$
  U_k\le C\left[\sqrt p\,\sqrt{Y_R/R^3}
        + p^{3/4}\sqrt{A_R}\,(Y_R/R^3)^{1/4}
        + p R^{-\epsilon/2} A_R\right].                              \tag{6}
$$
若另有 (4)，即得 $U_k\le C (1+\mathcal T_r) R^{-\epsilon_0} A_R$。因 $r$ 与 $R$ 只差固定倍率，这里可以直接在半径 $R$ 的估计中取支于小盒的权。

在[标准柱中段](../../large-charge/pinnedcharge.md#保持原柱曲率及低荷谱)按任意表减边，取 $T=\mathcal T_R\ge1$，不要求刷新曲率纪录。在 (4) 上，
$$
 \sum_{e\subset I}\Delta_e
        \le c \frac{T}{1+\mathcal T_r}
                     R^{\epsilon_0}\frac{R^3}{X_R}
      \quad\Longrightarrow\quad
       \mathcal T_R(\beta_\chi-\Delta)\ge T/2 .                       \tag{7}
$$
由[逐边平方上界](../../large-charge/harmonic.md#有限图结论)在中段每边用 $U_k$ 计费即得。这里未断言 (4) 的半径同时是曲率纪录，故保留了两个曲率值的比。

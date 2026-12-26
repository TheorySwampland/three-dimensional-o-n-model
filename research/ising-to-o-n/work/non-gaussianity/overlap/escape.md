# 两枚外端响应之间的真实桥必须局限在小盒内

[两尺度下界](../onset/ratio.md#结论)已排除本文三维应用中 $v=o(u^{2+\eta})$ 的反设。保留下列独立的估计和原来的条件推论。

**研究推导，待复核。** 在[分离切口的定位](../newton/locate.md)中，即使两端位置相同，中间的实际桥也可能离开一座近盒。这里把**桥的整条轨迹**添进定位。主要一步是留出一枚真空圈，先付大直径，再对其余各访用高矩。距离幂因而可以越过二。最后给出一个[树的限制](tree.md)，说明反向比较会用到有限图以外的输入。

## 设定

采用[两座分离窗](../newton/cross.md#两座窗和一次换色)的三维零场最近邻单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取该温度的周期热力学极限。仍记普通轴值 $g_r$、二荷轴值的平方根 $b_r$、普通盒和 $X_r$，改取
$$
  2\le\rho<3,\quad b_l\lesssim(r/l)^\rho b_r\ (1\le l\le r),
      \qquad X_s\lesssim s^3g_s,\qquad s\ge C r,\qquad
         u=g_s/g_r,\quad v=b_s/b_r .
$$
$C$ 固定充分大。$\lambda$ 为内胞 $D=Q_{\lfloor c_0 r\rfloor}$ 上的均匀概率。把该页的内壳窗及外窗分别除以 $\sqrt{g_r},\sqrt{g_s}$，记成 $F,W$，其中 $\operatorname{dist}(D,\operatorname{supp}F)\gtrsim r$。

在大偶周期图上取两个正交块 $A,B$，维数分别至少一和恰好二。给定各块的平方振幅和剩余坐标，以 $K,V$ 为条件图 $A,B$ 的单实轴二点，实轴乘 $\sqrt2$ 并带实际半径。写
$$
   L=V(W,W),\qquad P_i=\lambda_i V(i,W),\qquad
   K_d(i,j)=\int\mathbf1_{\{\operatorname{diam}\gamma\ge d\}}\,
                                      d\mu^A_{ij}(\gamma),
$$
即在 $K$ 里只计直径至少 $d$ 的普通桥，直径用周期最大范数。对 $0<\alpha\le1$ 写
$$
              Q_d(i,j)=K_d(i,j)^\alpha K(i,j)^{1-\alpha}
$$
为逐项幂，$\alpha=1$ 时就是 $K_d$。期望按初图振幅原律计算，路径不先按自身质量归一。以下各式左边含期望或积分时可取热力学上极限。

## 直径尾

当 $\rho<6/(3-\alpha)$，对充分大的任意固定整数 $p$，置
$$
           \theta=\frac{p-2}{p-1},\qquad
                     \gamma=\frac{3\rho}2-3+\frac3{2p}.
$$
则对 $1\le d\le r$，
$$
 \boxed{\qquad
      \mathbb E\,\frac{Q_d(P,P)}{\sqrt{1+L}}
                      \lesssim_p b_r^2 v^{\theta/2}(r/d)^\gamma .
         \qquad}                                                    \tag{1}
$$
所以 $\alpha=1$ 允许全部 $2\le\rho<3$。在 $2\le\rho<12/5$ 还可取 $\alpha=1/2$。将 $K_d$ 换为命中任意距 $D$ 至少 $d$ 的集合的质量仍然成立。

### 一枚圈上的两个代价

记 $\Lambda$ 为[一枚真空圈的计数均值 (2)](../insert/sample.md#真空圈的大小)，包括零步圈，用未定标的实际时间 $T_i$，$T_E=\sum_{i\in E}T_i$。对任一边长可比于 $l$ 的盒 $E$，$1\le l\le r$，任一充分大偶数 $k$，有
$$
 \begin{aligned}
    \int T_E\mathbf1_{\{\operatorname{diam}\gamma\ge d\}}\,d\Lambda
                                &\lesssim l^3 b_r(r/d)^\rho,\\
    \int T_E^k\,d\Lambda &\lesssim_k (l^3 b_r(r/l)^\rho)^k .
 \end{aligned}                                                      \tag{2}
$$
首式在 $E$ 内一枚时间上开根。从该点出发必触及以该点为心、半径 $\lfloor d/4\rfloor$ 的六个坐标面之一。由[根闭迹触面 (4)](../../continuity/real-wick.md#反射图和二阶球谐)，质量至多 $C b_{\lfloor d/4\rfloor}$，有限图中每个镜面均连周期对面一起取。$d$ 有界时直接用根总量，因 $r^\rho b_r$ 有正底。

次式保留[外桥分格 (4)](../arrival/apart.md#从外窗出发后在内盒的访问矩)的纯圈版本。具体地，在边长 $a\lesssim l$ 的子胞，先取 $k$ 枚相距至少 $a/J$ 的标记，$J$ 充分大且固定。在所选圈上按时间次序断开，沿每一循环次序交替安放 $z^2,\bar z^2$，偶数阶使首尾也异号。所需有序质量是该物理矩里的指定配对乘固定常数，因为第一枚标记给一枚开根，其后均为[实际时间切口](../traceaxis/active.md#普通链的绝对时间)，其余配对非负。故按[分离多点 (1)](../twoplane/envelope.md#分离多点)得该胞分离部分至多
$$
                     C_{k,J}(a^3 b_r(r/a)^\rho)^k .
$$
在各圈的胞内时间上独立抽取 $k$ 点，若相距至少 $a/J$ 的概率不足一半，有某个边长约 $a/J$ 的子胞承载至少 $c_k$ 比例的时间。确实某对距离不足 $a/J$ 的概率有正底，一个这样的球只交有界个子胞。故全胞 $k$ 次矩至多是分离部分的两倍加子胞 $k$ 次矩之和乘 $C_k$。只要 $k(3-\rho)>3$，可取 $J$ 使 $C_kJ^{3-k(3-\rho)}<1$。整格取等分到边长有界为止，底层由 $T_i\le1$ 及开根总量付清。逐层迭代得 (2)。

### 两枚真实切口

用 $\sum_l$ 表对 $D$ 内 $l\le1\vee|i-j|_\infty<2l$ 的点对求和，$l$ 为二进数。令 $t=l/r,\ a=d/r,\ \omega=(k-2)/(k-1)$。有
$$
 \begin{aligned}
   J_l&=\mathbb E\sum_l \lambda_i\lambda_j Q_d(i,j)V(i,j)\\
      &\lesssim_k b_r^2 t^{3-2\rho}
                             \min\{1,(t/a)^{\alpha\omega\rho}\}.
 \end{aligned}                                                      \tag{3}
$$
先把 $Q_d$ 换为 $K$，按[两块普通桥](../traceaxis/color.md#一份公共的底层测度)，$\mathbb E K(i,j)V(i,j)$ 为二荷二点的一半，同点时也成立。因此有不带最小值的上界。

再换为 $K_d$。此时是同一对真实桥并要求第一条直径至少 $d$。把它们在 $i,j$ 接成一枚圈，所得质量至多
$$
              C_N\int T_i T_j\mathbf1_{\{\operatorname{diam}\gamma
                                              \ge d\}}\,d\Lambda .
$$
确实一处开根、另一处切开，即为该两条桥。同点也按两次标记取时，仍只放宽了直径限制。用边长 $O(l)$ 的盒覆盖此档点对，共需 $O((r/l)^3)$ 份。在各盒用 (2) 和 Hölder 得
$$
   \int T_E^2\mathbf1_{\{\operatorname{diam}\gamma\ge d\}}\,d\Lambda
             \lesssim_k (l^3 b_r a^{-\rho})^\omega
                             (l^3 b_r t^{-\rho})^{2-\omega}.
$$
乘盒数及 $O(r^{-6})$ 的位置权，得到 $\alpha=1$ 时的 (3)。再按振幅和点对一起插值即得通式。

### 与外桥两访合计

记 $z$ 为含半径的 $B$ 块复读数，
$$
          d_{ij}=\tfrac12\langle z_i z_j\bar z_W^2\rangle_B,\quad
          I_l=\mathbb E\sum_l\lambda_i\lambda_j K(i,j)d_{ij}.
$$
按[同一外桥两访 (7)](../newton/cross.md#两份平方)及其逐档证明，只需 $\rho<3$ 就有
$$
           I_l\lesssim_p b_r^2 v^\theta t^{3-\rho-3/p}.
$$
这里 $K$ 选任意一根正交实轴，另一块两轴给两根去外窗的桥，积分回到原图仍是所引的同一质量。用[逐对双角比较](../arrival/apart.md#有限图上保留位置对)，
$$
   \frac{V(i,W)V(j,W)}{\sqrt{1+L}}
                   \le\sqrt{2d_{ij} V(i,j)}+2d_{ij}.
$$
乘 $\lambda_i\lambda_j Q_d(i,j)$，用 $Q_d\le K$ 和 Cauchy 得此档贡献至多 $\sqrt{2 I_l J_l}+2I_l$。第一项至多
$$
           C_{p,k} b_r^2 v^{\theta/2} t^{-\gamma}
                               \min\{1,(t/a)^{\alpha\omega\rho/2}\}.
$$
取 $p,k$ 足够大，$\rho<6/(3-\alpha)$ 保证 $\alpha\omega\rho/2>\gamma>0$，另有 $3-\rho-3/p>0$。按二进档合计即得 (1)。

## 外部自旋的预测

固定 $0<c_1<c_2$ 使 $\operatorname{dist}(D,\operatorname{supp}F)>2c_2 r$。给定振幅以后，在 $A$ 块条件图中读距 $D$ 至少 $d$ 的所有自旋，记观测集为 $S$。令 $X$ 是 $A$ 内一根实轴，$H(i,j)$ 为 $X_i,X_j$ 各自对这些资料的条件均值之内积，$J(i,j)$ 为 $i\to j$ 普通桥命中 $S$ 的未归一质量。每图有
$$
          0\le J(i,j)\le H(i,j)\le 2K(i,j),\qquad
                K(P,F)^2\le H(P,P)K(F,F)                            \tag{4}
$$
其中 $1\le d\le c_2 r$。第一串见[共同观测 (1)](../../continuity/predict-ward.md#一任意共同的观测集)，一维时同取该文所引的[实向量协方差比较](../../continuity/real-wick.md)；后式因 $F$ 全被观测。由[内外一访](../newton/cross.md#两座窗和一次换色)及固定四阶矩上界，
$$
  \mathbb E K(P,F)\gtrsim b_r\sqrt u,\qquad
                     \mathbb E \sqrt{1+L}\,K(F,F)\lesssim1 .
$$
因此沿 $v=o(u^{2+\eta})$ 的列，$\eta>0$，取 $(2+\eta)\theta>2$，统一于 $c_1r\le d\le c_2 r$，
$$
     \mathbb E\frac{H(P,P)}{\sqrt{1+L}}\gtrsim b_r^2u,\qquad
       \mathbb E\frac{J(P,P)}{\sqrt{1+L}}=o(b_r^2u).
$$
第一式由 Cauchy，第二式用 $J(i,j)\le K_d(i,j)$ 于 $D$ 及 (1)。所以几乎全部预测平方都须来自 (4) 的差值。只要 $b_r^2 v^{\theta/2}(r/d)^\gamma=o(b_r^2 u)$，相同结论也可用于更近的观测集，甚至允许给出振幅后再选 $S$，只须其与 $D$ 的距离下界及对 $F$ 的覆盖不变。

还有逐对的限制。按质量 $\lambda_i\lambda_j V(i,W)V(j,W)H(i,j)/\sqrt{1+L}$ 加权振幅及位置对，分母取总质量。若 $\rho<12/5$ 且 $c_1r\le d\le c_2 r$，则对任一固定 $\delta>0$，
$$
     \Pr\{H(i,j)\le\delta^{-1}\sqrt{K_d(i,j)K(i,j)}\}\to0 .
$$
这是 (1) 取 $\alpha=1/2$ 的结果。尤其所选两位置必须相距 $o_{\Pr}(r)$，因为在间距至少 $d$ 时 $K_d=K$，可把 $d/r$ 取为任意小的固定正数而仍上控同一份给定预测的加权质量。此处本可只对原命中用 (1)，但同时约束了两位置之间另开任意方向远行再回来的可能性。

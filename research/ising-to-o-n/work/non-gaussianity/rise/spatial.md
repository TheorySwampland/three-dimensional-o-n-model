# 跨过整条真实桥以后，普通二点位置表的熵

**研究推导，待复核。** 三维最近邻零场 $N=3,4$，先在偶周期磁化率端点 $\beta_*$ 取同温周期热力学极限。取 $3/2<\rho<2$ 宽二荷纪录 $s$，用 $g=g_s$。先考虑原图，下面再列出有效图的局部版本。取固定倍盒 $K_s$，令 $w,f$ 为非负体窗，均支于 $K_s$，高度至多 $C/(s^3\sqrt g)$，按 $V_q(w,f)=1$ 归一。所有格点仍用格点坐标。

## 末图的联合位置密度

读实际桥 $\nu=\mu^q_{w,f}$，扣到 $t$ 的图记为 $q_t$，末图为 $p$。这里 $q=\mathbf1$。令
$$
          Z_{ij}=\frac{V_p(i,j)}{g},\qquad
            \mathcal C_s=s^3g^{8/5}\asymp
                        (X_s/s^{9/8})^{8/5}.
$$
等价用[磁盒和的单位](../twoplane/regular.md#结论)。对 $i,j\in K_s,\ |i-j|_\infty\ge\delta s$，有
$$
      \boxed{\qquad
          \mathbb E_\nu Z_{ij}\log(1+Z_{ij})
                          \lesssim_{\delta,K} 1+\mathcal C_s .
                     \qquad}                                       \tag{1}
$$
此处及以下原图的末图上界可对任意固定 $s$ 的热力学上极限读取，常数也可依赖固定的窗界和纪录常数。下文的有界性推论要求沿所用子列 $\mathcal C_s$ 有界。仅有磁盒和上指数 $9/8$ 不足以代入该条件。

### 从报告时的导数到末图

先给有限图步骤。任一非负二点探针除以任一正常数，当前读数为 $P_t$，末图读数为 $P_*$。令 $M_t=\mathbb E_t P_*$，则按[当前点的比较](../traceaxis/charge.md#当前点的直接代价)，$0\le M_t\le P_t$。对任意真实报告 $\tau$，置 $\Phi(v)=v\log(1+v)$。则
$$
        \mathbb E\Phi(M_\tau)
                \le \Phi(P_0)+P_0+
                         3\mathbb E\int_0^\tau |dP_t| .            \tag{2}
$$
确实按[连续半径和后验鞅](../traceaxis/charge.md#末图和连续路径)对切线
$Z_t=\Phi(P_t)-\Phi'(P_t)(P_t-M_t)$ 作分部。鞅部分在有限图可停，漂移部分为 $-\Phi''(P_t)(P_t-M_t)dP_t$，绝对值至多 $2|dP_t|$。又
$$
           0\le\Phi(M_t)-Z_t
                  \le P_t\Phi'(P_t)-\Phi(P_t)\le P_t .
$$
在 $t=\tau$ 取一次均值，$P_\tau\le P_0+\int_0^\tau|dP_t|$ 即得 (2)。若初端随机，起始真实报告也留着初端，切线的上界仍为 $\Phi(P_0)$。

### 真实路径的每个距离档

取 $P_t=V_{q_t}(i,j)/g$。$P_0\lesssim_{\delta,K}1$。对于任意固定 $A$，令 $\tau$ 为出 $Q_{As}$ 的第一步或全程结束之先。由[分开两探针的总变差 (1)](variation.md#结论)，
$$
             \limsup_{\rm vol}\mathbb E\int_0^\tau|dP_t|
                               \lesssim_{\delta,K}\mathcal C_s,     \tag{3}
$$
常数与 $A$ 无关。若 $V_q(f,f)>1$，先把 $f$ 缩小、$w$ 放大同一倍数。由原图行和，倍数有界。

具体在该式取活动点 $k$。先取包含 $K_s$ 的充分大固定倍盒。在此内 $V_q(w,k),p_k,p_i,p_j\lesssim\sqrt g$，且
$$
 M_k(i)\lesssim g
    \left(1+\left(\frac{s}{1+|i-k|_\infty}\right)^\rho\right).
$$
这里 $M_k(i)$ 是[总变差](variation.md#结论)的磁响应上界，和鞅 $M_t$ 无关。用了[向内增长](../twoplane/regular.md#结论)和[逐点比较](../../continuity/prediction.md#逐点的尺度比较)。对 $j$ 也成立。两处奇性分离，$29\rho/30<3$，故将该盒求和且除以探针单位 $g$ 的上界为
$$
           C s^3 g^{1/2+58/30+2/15+1/30-1}
                          = C\mathcal C_s .
$$
往外在 $|k|_\infty\asymp Ls$ 的二进档，$V_q(w,k),p_k\lesssim\sqrt g/L$，$M_k(i),M_k(j)\lesssim g/L$。该档至多 $C\mathcal C_s L^{3-1-58/30-4/15}=C\mathcal C_s L^{-1/5}$，一致可和。这里各项先在固定盒取热力学极限，并未在有限周期的对侧用无限图衰减。

在 (2) 左侧只保留走完的部分，此时 $M_\tau=P_*$。由[过面镜像](../../continuity/real-wick.md#反射图和二阶球谐)对六面求和及轴向衰减，出盒的概率在热力学上极限至多 $C/A$，见[两端之间的留盒](../twoplane/cut.md#总代价)。固定 $s$ 时 $Z_{ij}\le 2/(Ng)$，故可再送 $A\to\infty$，证得 (1)。

## 报告以后选位置对

假设 W，$\mathcal C_s$ 有界，$f$ 取固定非零光滑磁窗，$w$ 如前。则在全部前缀上，对 $K_s$ 内的格点对集 $\mathcal E$ 有
$$
  \boxed{\quad
   \lim_{\epsilon\downarrow0}\limsup_s
      \mathbb E_\nu\!\sup_{\tau,\ |\mathcal E|\le\epsilon s^6}
           \sum_{(i,j)\in\mathcal E} f_i f_j\, V_{q_\tau}(i,j)=0 .
       \quad}                                                       \tag{4}
$$
允许先看完步列才选同一时刻和整份位置对。先说明 (1) 的近对补充。设 $Z_\delta$ 为末图全部 $|i-j|_\infty\le\delta s$ 的 $f_i f_j V_p(i,j)$ 之和。由[末图负关联](../saturation/weak/passive.md#一份正实部不等式)及磁核行和，
$$
              \limsup_s\mathbb E Z_\delta\lesssim \delta^{3-\rho}.
$$
令 $Z^{>L}$ 为全部 $V_p(i,j)>Lg$ 的相应和。其均值趋零，先去掉近对再用于远对的 (1)。两份和都至多 $V_p(f,f)$，后者有高矩，故均可取二次均值。

在任意当前表上用 (2) 证明中的 $M_t\le P_t$，对各项应用后加和。对 (4) 中的任一选择，上界为
$$
  C L\epsilon +\mathbb E_\tau Z^{>L}
       + V_{q_\tau}(f,f)-\mathbb E_\tau V_p(f,f) .
$$
最后一项非负，其平方至多当前 $f$ 的未归一第四亏损，由[单弱腿交错](../traceaxis/tilt.md#同向与反向倾斜)。按[各个前缀 (1)](../spur/lock.md#第一枚根不能单独消失)上控为末图亏损的条件均值乘常数。末图亏损有界于方差平方，按[同窗恢复](../arrival/linear.md#结论)趋零于一次均值，且有更高阶矩。故后两项的上确界以 Doob 界处理。固定 $L$ 先令 $\epsilon\downarrow0$，再令 $L\to\infty$ 即得 (4)。

特别在报告上以正比于 $f_i f_j V_{q_\tau}(i,j)$ 的权抽一条新桥的两端，位置对的小体积分量一致消失。这里是**另开桥的两端**，没有将[报告图上两枚以后的时间](common.md#结论)改作这种抽样。

## 有效图上只付内盒

改用[非零弱臂起步](../frame/restart.md#结论)的合格表 $q$、向外幂、W 及非负弱端 $w$，仍取 $V_q(w,f)=1$。$K_s$ 取在 $f$ 有正底的内紧盒中，$q_i=1$ 于此。在这个设置没有假设弱端所在处到达盒以前的变化小。仍有
$$
 \boxed{\quad
  \int d\mu^q_{w,f}\int\mathbf1_{K_s}(I_t)
        \sum_{x,y\in K_s} f_x f_y\, |dV_{q_t}(x,y)|
                     \ \lesssim_K\ \mathcal C_s .
      \quad}                                                        \tag{5}
$$
时间取原始单位或定标单位等价。事实上每一项 $V_{q_t}(x,y)$ 的绝对微分上界都按[两腿的总变差](variation.md#结论)里的 $B_{I_t}^{q_t}$ 给出。对 $x,y$ 先加和，右侧正好放大至两根都用 $f$。在 $K_s$ 内有 $p_i\lesssim\sqrt g$，$V_q(f,f)\asymp1$，按固定倍数放缩方差即可。于是合计上界
$$
        C\sum_{K_s} G(w,i)p_i^{11/5}
                         \lesssim s^3\sqrt g\,g^{11/10}.
$$
最后用 $f_i\gtrsim s^{-3}/\sqrt g$ 和真实弱桥的归一。对原图，(5) 同样成立，且无须 $f$ 有正底。有效图上该结论不含外盒的变差，故未在任意一份旧路后推出 (1) 的全程版本。

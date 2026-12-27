# 在真实表上把单根命中传到正场

研究推导，待复核。用[真表普通幂](board.md)的条件和[窗权](aperture.md#分母与结论) $w(s)$。取任意固定 $h_0\ge2$，$R=2^N$，$R^{1/h_0}\le s\le R$ 为二进半径。在一张给定表上，有限角图于 $z+Q_{Ls}$ 完整，$L$ 充分大固定，其余可任意删弱，支在该盒外的纵场 $h\ge0$ 有限。外根为 $x$。记 $G$ 为撤场的含半径点积，$m_i$ 为当前 $r_i\cos\theta_i$ 的均值，$K_h$ 为带两端半径的横向单色二点。$\mu_{xh,h}$ 是从 $x$ 到全部场端的实际横路，总质量 $m_x=K_h(x,h)$。定义
$$
          B_s(m)=\sup_{D\subset z+Q_{3s}}
                   \frac{w(m_D)}{w(s)}\operatorname{av}_{i\in D}m_i
$$
其中 $D$ 是任意边长 $m_D\ge1$ 的格点立方盒，$F_s$ 是 $z+Q_{3s}$ 的均匀概率。以 $\lambda$ 为**原始零场表律**，$h$ 不改变本页取表规则。

## 结论

有 $\rho_0>0$，在概率至少 $1-O(R^{-10})$ 的表上，同时对 $z\in Q_{C R}$、所给的全部尺度及图、场、根，
$$
     \boxed{\quad
       B_s(m)\le\rho_0\sqrt{g_s}
         \quad\Longrightarrow\quad
       \mu_{xh,h}\{\text{命中 }z+Q_s\}
              \lesssim B_s(m)\,G(x,F_s)/g_s .
        \quad}                                                      \tag{1}
$$
$C$ 可预先任意固定。估计无需另付 $s$ 的小幂或窗权。这里不预设真表在冻结后具有平移或反射不变性，也未把 $m_i$ 的上盖作为任何齐次场的已知结论。

## 缩小窗以后的场门槛

写 $s=2^i$，
$$
         m_s^*=w(s)^{-1}\min_{0\le j\le i}
                                    w(2^j)\sqrt{g_{2^j}} .
$$
由[滑动预测](mirror.md#放大固定倍数)，$m_s^*\asymp\sqrt{g_s}$，因为 $W_i-W_{i-1}\to0$。若 $B_s(m)\le\rho\,m_s^*$，那么对 $t\le s$ 的任何三倍盒仍含于当前三倍盒的小窗，任一余图的 $m'$ 都满足
$$
              B_t(m')\le [w(s)/w(t)] B_s(m)\le\rho m_t^* .
$$
这里用固定表的角 Ginibre。令 $A(s)\ge1$ 为 (1) 在这个改动门槛下、右端分母用 $u_s=X_s/s^3$ 时所需的最小常数，允许中心域如[多窗单根](aperture.md)随尺度扩大。恒有 $A(s)\lesssim w(s) X_s$。确实首达 $i$ 时，磁化 $m_i$ 除 $r_i^2$ 至多是 $C\sum_{j\sim i}m_j$，用[场端的同一首步](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，$i$ 本地无场。撤掉前缀上的场，再以任意一条 $i$ 至 $i$ 的撤场链续接，故费用逐点为 $C w(s)B_s(m)$ 乘原图 $G(x,i)$。这个比较在实际端点半径任意小的表上也成立。

## 固定一次跳步

用[真表损失](sprout.md#结论)取 $\eta=1/12$，再取固定大二进倍率 $t/r$，使 $d_t\le\xi d_r$ 于所有 $t$，由[荷比严格下降](board.md#传到全格距)。全部历史的常数已统一。$L$ 取到容纳这组局部试验。先取固定大倍率 $K=s/t$，最后令 $\rho>0$ 充分小。将证
$$
        A(s)\le C\max\{K^8,\,K^{-1/12}[w(s)/w(t)] A(t)\}             \tag{2}
$$
于上述典型表及全部所需格长上，$C$ 不读 $K$，门槛 $\rho$ 可以读 $K$。不使用无界 $K$ 的统一例外概率。

列明[零场跳步](leap.md)及[带场网格](../../../ising-to-o-n/work/xy-cft/twoleg/grid.md#共用的磁矩)的结合。取 $A(s)>C K^8$ 的近见证，记命中质量为 $P$，$f=B_s(m)$，$X_0=G(x,F_s)$。改用共同损失
$$
             \mathcal L(p)=C_h(F_s-F_s)-C_h^p(F_s-F_s)
$$
于带场原路及撤场后 $x$ 至 $F_s$ 的普通链上。$C_h$ 是复荷矩，余图扣除已用的实际时间再读入外腿振幅，故 $\mathcal L$ 连续不减。按[场中实际配对损失 (4)](../../../ising-to-o-n/work/xy-cft/aperture/charge.md#前缀上所有固定比例的磁矩)，
$$
            \int\mathcal L(p_{\rm end})\,d\mu_{xh,h}
                 \le 2G(x,F_s)m(F_s)\le2X_0 f\lesssim P u_s/A(s).
$$
仍用 $K^{-8}u_s$ 的门槛及原来的首次入选。未含后段的正场前缀权不超过同一绝对时间的撤场权，因余图与原图的增场配分比由角 Ginibre 至多一。故[选窗 (4)](leap.md#选窗与共同磁矩)改为首项 $B_z$ 读带场实际余程，前缀积分 $\int_*$ 全取撤场权，且
$$
        B_z\le A(t)\,[w(s)/w(t)]f\,G^p(w,V_z)/u_t .
$$
$V_z$ 为选中的三倍小窗，$w$ 为入口点，此处与窗权 $w(\cdot)$ 用括号区别。

余下证明都在**撤场**的余图上。对于任意两个普通窗，
$$
       G(D,E)-G^p(D,E)
              \le C_h(D-E)-C_h^p(D-E)+m(D)m(E)
$$
由[两枚场配余项](../../../ising-to-o-n/work/large-charge/cavitymoment.md#从撤场图回到零场)。故在所用的任一三倍小窗 $V_z$，达到门槛以前及正好达到时，普通核损失至多
$$
 \begin{aligned}
    G(V_z,V_z)-G^p(V_z,V_z)&\lesssim K^6 K^{-8}u_s+4 f^2,\\
    G(V_z,F_s)-G^p(V_z,F_s)&\lesssim K^3 K^{-8}u_s+2 f^2 .
 \end{aligned}
$$
用了固定 $K$ 后 $w(s)/w(t)\le2$。选 $\rho^2\le K^{-8}$ 即有[普通行的上、下盖 (5)](leap.md#确定的远处窗)所需的全部平均损失。对于其中的远窗 $Y_z\le F_s$，损失逐点非负，故仍有同样上界。

于是每份入选前缀可按零场跳步原样应用[真损失](sprout.md#结论)，所换的 $Y_z$ 或 $F_s$ 不含场。停后损失用同一撤场开迹行和，实际首达时刻只依前缀，配分比仍分段相消。故 $Z$ 在撤场桥上的积分有上、下界
$$
        K^{1-1/12} X_0
               \left(\frac{A(s)w(t)}{A(t)w(s)}\right)^3
                  \lesssim\int Z\,d\nu_{xF_s}
                  \lesssim K^{2/3} X_0.
$$
这就证明 (2)。

## 不用先取得齐次场上界

先在 $i\ge N/h_1$ 工作，$h_1>100h_0$ 足够大。由 (2) 选取 $K$ 足够大，使 $C K^{-1/12}[w(s)/w(t)]\le K^{-1/24}$，再选上述 $\rho$。常数可按固定 $h_1$ 选择。不断下降固定倍率，末层 $s_0\in[R^{1/h_1},K R^{1/h_1}]$ 的粗上界至多 $C_K R^{3/h_1}$，在 $s\ge R^{1/h_0}$ 处已被 $(s_0/s)^{1/24}$ 吸收。所有固定几何及中心的表要求如[共同好表](altitude.md#典型表的共同要求)，固定倍率过多只改变格距门槛。最后取 $\rho_0$ 使 $\rho_0\sqrt{g_s}\le\rho m_s^*$，得 (1)。

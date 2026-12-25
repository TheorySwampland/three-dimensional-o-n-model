# 在真实首达点的前方，近场响应至多为时间比例的平方根乘长度

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，偶周期磁化率端点 $\beta_*$，W 及[宽二荷纪录](../tensor/apply.md#结论)。沿同一共同子列用 $\alpha,G$ 及[参考过程尺度](hazardwall.md) $\Phi$。只用未动半空间内的两次有序访问和**没有首达筛选**的一个衰减时间切口。无须完整轨迹的极限，也无须各尺度的相对幂增长。

## 结论

定标起端 $w\ge0$ 光滑紧支，支在 $x_1<0$，用普通磁单位。真实步列首次到格面 $x_1=0$ 的入步停下，先不读该次停留，记定标到达点为 $y$。固定面上紧区 $K$。同[真面比较](faceprobe.md#两个窗之间的比较)，取成功到达且 $y\in K$ 的裸前缀测度 $d\nu$，$q$ 为这份记录的余图，实际活动点为 $Ry$。终窗 $f$ 用格点权 $f(i/R)/(R^3\sqrt{g_R})$。选一个光滑的 $0\le\eta\le1$，在单位球等于一，支在半径二的球内，写
$$
       f_{r,y}(x)=\mathbf1_{\{x_1>0\}}\eta((x-y)/r),
       \qquad q_0(r)=r/\sqrt{\Phi(r)} .
$$
对每个固定 $r$ 依次先热力学后格距，上极限记成
$$
          A(r)=\limsup_R\frac1{\Phi(r)}
                             \int V_q(Ry,f_{r,y})\,d\nu .
$$
同一极限顺序也用于没有额外标注的误差。则对任意 $\epsilon>0$，
$$
           \boxed{\qquad A(r)\ \le C_{\epsilon,K,w}\,r^{-\epsilon}
                                  q_0(r)\qquad(0<r\le1).\qquad}       \tag{1}
$$
固定一个非零非负终窗 $g$ 支在开正侧，按原 $w\to g$ 桥归一。令 $\pi_{r,y}$ 为前方 $r$ 级概率窗，支在 $B_r(y)\cap\{x_1>0\}$，密度至多 $C/r^3$。则
$$
 \limsup_R \mathbb E_{w,g}\left[
    \mathbf1_{\{y\in K\}}\,
           \frac{V_q(Ry,\pi_{r,y})}{V_q(Ry,g)}
             \frac{r^3}{\Phi(r)}\right]
                       \lesssim_\epsilon r^{-\epsilon}q_0(r).       \tag{2}
$$
这是裸前缀公式及 (1) 的直接推论。取普通正支窗使 $p_g=G*g$ 在所需的紧区有正下界。由[末标记换窗 (2)](witness.md#设置和结论)还有
$$
 \limsup_R\mathbb E_{w,g}
            [\mathbf1_{\{y\in K\}} L(f_{r,y})/\Phi(r)]
                       \lesssim_\epsilon r^{-\epsilon}q_0(r).       \tag{3}
$$
特别在 $\Phi(r)\gtrsim r^p$、$p<2$ 的分支，(1)–(3) 的右端可取 $O(r^\delta)$，任意 $0<\delta<1-p/2$。这迫使真实首达以后在前方近区的自然时间占比消失。对任意选定的 $r\downarrow0$ 序列，若 $q_0(r)$ 只在该序列上按幂下降，结论在该序列上也有效。若 $G$ 为牛顿核，(1) 本身没有这种增益。

## 一访之前的屏蔽

以下写 $M(k)=\int V_q(Ry,k_y)\,d\nu$，$k_y$ 可随到达点选取。设 $g$ 如上。取大二进常数 $K_1\ge16$，令 $d=K_1 r$。先假定 $2r\le d<r_0$，$r_0$ 用[随高度递减的杀死率](hazardwall.md#结论)。对 $\sigma<1/2$ 固定充分接近 $1/2$，用该页的光滑紧支势 $v=v_d$，支在 $x_1>d/2$，且 $v\le M_0/\Phi(x_1)$，$M_0$ 仅依赖 $\sigma$。支撑可全放在固定紧区。

取 $\phi_y=f_{r,y}/p_g$，$U_t(v)$ 为到定标时刻 $t$ 之前的势积分，$I_t$ 是该时的定标位置。按一访换窗，
$$
    \alpha M(f_r)
       =\int \mathbf1_{\{y\in K\}}\int\phi_y(I_t)\,dt\,d\mu_{w,g}
                                                             +o(1).
$$
右边用 $1\le e^{-U_t(v)}+U_t(v)$。第一项去掉首达筛选，将 $\phi_y$ 放大到 $C\mathbf1_{\{\operatorname{dist}(x,K)\le2r\}}$，由[普通桥的衰减切口 (2)](../saturation/zero.md#宽纪录)及[参考势上界 (2)](hazardwall.md#结论)，它的上极限至多
$$
      C\int_{\operatorname{dist}(x,K)\le 2r}(G_v w)(x)p_g(x)\,dx
                  \ \lesssim\ r\Phi(d)^\sigma .
$$
也可直接用支在 $3r$ 邻域的光滑上包络。第二项是先 $v$ 后 $\phi_y$ 的有序二访，按[两次末标记换窗](witness.md#设置和结论)恰为
$$
                  \alpha^2 M(v p_{f_r})+o(1),\qquad
                 (v p_{f_r})_y(x)=v(x)(G*f_{r,y})(x).                \tag{4}
$$

这里和下文都先固定半径。对随 $y$ 连续变化的母窗可按 $y$ 作有限分片，片指标属于首达筛选。若时间窗或终窗达到开正侧的边界，先在 $x_1\le a$ 截为零再送 $a\downarrow0$。确实普通端落在该薄条内的未筛选质量趋零，由磁二点的[紧区可积上界](../twoplane/regular.md#结论)可知。时间窗截断的费用由去掉筛选后同一薄条的普通时间矩控制，极限按[普通桥公式](../saturation/zero.md#宽纪录)和 $G$ 局部可积性为零。相应势的误差在紧区一致趋零。故以上使用的开半球窗不要求 $\rho<2$。

## 在每一层上少付一次体积比

对任意 $a>0$，
$$
        \int_{|x|\le a}G(x)\,dx\asymp\Phi(a),
        \qquad G(a)\lesssim a^{-3}\Phi(a).                           \tag{5}
$$
前式在每个 Yukawa 核上积分即得，后式由径向单调性。下文不将后式反用。

对 $d/2\le t\le D$，考虑一份 $[0,1]$ 的光滑磁窗 $k_y$，支在
$$
                   |x-y|\le 2D,\qquad t/4\le x_1\le2t .
$$
令 $h_y=f_{4D,y}$。在 $k_y$ 的支撑上 $p_{h_y}\gtrsim\Phi(D)$，因为可在 $x$ 周围放半径 $D$ 的上半球。另一方面
$$
      \sup_x p_{k_y}(x)
        \lesssim \Phi(t)+
             \sum_{t\le s\le 8D}\frac{t}{s}\Phi(s)
        \lesssim \frac{D}{t}\Phi(t).                                 \tag{6}
$$
中间为二进和。在半径 $s$ 的球内薄条至多占 $Ct s^2$ 的体积，用 (5) 和 $\Phi(s)/\Phi(t)\le(s/t)^2$；更远处直接用 $G(4D)$。对 $k_y$ 和 $h_y$ 应用[两个终窗的比较 (1)](faceprobe.md#两个窗之间的比较)，其中前者是该式里的 $g$。故
$$
       \limsup_R M(k)
          \lesssim \frac D t\,\frac{\Phi(t)}{\Phi(D)}
                      \limsup_R M(f_{4D})
          \lesssim \frac D t\,\Phi(t)A(4D).                          \tag{7}
$$
只需用连续平移的固定母窗，可按上一节分片。也可用有限网格把每一片的 $k_y$ 从上放大、将 $h_y$ 从下缩小，半径和薄条厚度只改固定倍率。这里所用 Cauchy 是在每片上使用相同的常数再求和，并没有对每个真实活动点先写一个收敛速度。

## 远处二访的求和

将 (4) 中 $v$ 所在区域按 $D/2\le |x-y|\le D$、$t/2\le x_1\le t$ 覆盖，$D,t$ 从 $d$ 向上逐次翻倍，$t\le D$，$D$ 只到固定常数 $D_0$。在每个区域用上节的一份 $k_y$ 作上包络。由 $K_1\ge16$ 和 (5)，该区域上有
$$
      p_{f_{r,y}}(x)\lesssim r^3\Phi(D)/D^3,\qquad
                    v(x)\lesssim M_0/\Phi(t).
$$
所以把 (4) 除以 $\Phi(r)$，取上极限，由 (7) 在每个 $D$ 的费用至多
$$
 \begin{aligned}
      C M_0 \frac{r^3}{\Phi(r)}\frac{\Phi(D)}{D^3}
                         \sum_{d\le t\le D}\frac D t\,A(4D)
       &\lesssim\frac{M_0}{K_1}
                  \left(\frac{q_0(r)}{q_0(D)}\right)^2 A(4D).
 \end{aligned}
$$
特别使用的是 $1/K_1$，没有把同一大剂量一直收至远端。合并两项得
$$
       A(r)\ \le\
            C\frac{r\Phi(K_1r)^\sigma}{\Phi(r)}
             +\frac{C M_0}{K_1}
                \sum_{D=d,2d,\ldots\le D_0}
                   \left(\frac{q_0(r)}{q_0(D)}\right)^2 A(4D).
                                                                    \tag{8}
$$
所有常数在选 $K_1$ 前已经固定。

## 递推

取 $0<\epsilon<1$，令 $\sigma=(1-\epsilon)/2$。按 (3) 型的[尺度单调性](hazardwall.md#结论)，$\Phi(r)\ge r^2\Phi(1)$ 于 $r\le1$，故 (8) 首项至多 $C_{K_1,\epsilon} q_0(r)r^{-\epsilon}$。又 $q_0(r)$ 不减，且 $q_0(4D)\le4 q_0(D)$。把 (8) 除以 $q_0(r)r^{-\epsilon}$，右侧各较大半径的对应比值的系数之和不超过
$$
          \frac{C M_0}{K_1}
                   \sum_{j\ge0}(4K_1 2^j)^{-\epsilon}.
$$
现在才选 $K_1$ 使之小于 $1/2$。半径 $r_0/K_1\le r\le 4D_0$ 上比值已有界，只需把磁终窗放到共同固定大窗并去掉筛选。由大半径向下递推即得 (1)。

若想用此式排除 W，还需要同一真实首达点上强于 (2) 的**下界**。仅从[首达比较 (3)](faceprobe.md#两个窗之间的比较)得到的 $r^3/\Phi(r)$ 仍然太小。(3) 限制的是在该点前方花去的时间，没有排除离开该点很远后才产生下一个可见位置。

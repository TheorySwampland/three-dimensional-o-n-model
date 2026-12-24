# 整段带号反端的远反射与较短的级间间隔

**研究推导，待复核。** 三维最近邻零场球面铁磁，固定有限 $N\ge2$，采用[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta_*$ 的平移不变态，先取热力学极限。下面对[整段估计](../summable/interval.md)所用的增量改进[三腿远反射](remote.md)。关键在于将[净一荷割缝](../arrival/triple.md#风险项中的普通二点可以先扣掉)的比较窗放在两个尺度之间，用[格点镜射](turn.md)处理比较窗在根后方的部分。

## 结论

用 $L=-\Delta_{\rm lat}$，$\chi$ 为固定径向光滑函数，在单位球内为 $1/2$，半径二外为零。采用[四阶混合项](mixed.md)的 $V,z,S_p,\eta_t$。置
$$
       w_t=L[\chi(\cdot/t)],\qquad
       \widehat\eta_b^2=\sum_t 2^{-|\log_2(t/b)|/4}\eta_t^2 .
$$
本页 $u,b,t,R,s$ 等尺度取二进半径，$u$ 充分大，$\sum_b\widehat\eta_b^2<\infty$。取 $p$ 支在 $Q_{u/1000}$ 的格点概率，$b\ge u$，置
$$
     \delta=w_b-w_u,\qquad
                   Y=z_p^2\bar z_\delta-2V(p,\delta)z_p .
$$
存在固定的 $C,\kappa<\infty$，使得对任意 $M>0$ 及整数 $n\ge 2+\log_2(b/u)$，在距原点
$D\ge C b\log^\kappa(2+n)$ 的任一坐标整面上有
$$
     \boxed{\qquad
        D\,\|Y\|_\Theta^2
          \le C_M\left[
                  S_p(\delta,\delta)
                   +(b/D)^{1/8}\widehat\eta_b^2+n^{-M}\right].
            \qquad}                                                 \tag{1}
$$
这里 $\Theta$ 表反射加复共轭。旧上界在未中心化的 $z_p^2\bar z_\delta$ 上付 $b/D$，若要使它小于 $n^{-M}$，两个读数之间通常须空出 $O_M(\log n)$ 个二进层。现在只需 $O(\log\log(3+n))$ 个二进层，附加的半径比乘了可和量。取 $n$ 较大可以同时控制多组不同长度的区间。

## 选取中间尺度

记 $\lambda=\log(2+n)$。令 $\alpha$ 为[镜射变换 (3)](turn.md#对数长的距离比)所需的固定指数，可取 $\alpha\ge1$。选择半整镜面在 $D-1/2$，取二进 $R$ 使
$$
             C_1\lambda^\alpha\le D/R\le 2 C_1\lambda^\alpha ,
                      \qquad R/b\ge C_2\lambda^{2\alpha+8}.         \tag{2}
$$
只需在 (1) 取充分大的 $C$ 和 $\kappa=3\alpha+8$。$C_1,C_2$ 都是固定充分大常数，以容纳下文所有固定倍数的支撑和间隙。最后由同向转移压缩，半整面的估计也给整面。

先处理一个中间窗 $r(y)=R^{-3}f(y/R)$，其中 $f$ 为固定支撑、一致光滑界的**实**母窗。对于 $u\le t<b$ 写
$$
       \delta_t=w_{2t}-w_t,\quad
       H_t=z_p\bar z_{\delta_t}-V(p,\delta_t),\quad
               J_t(r)=H_t z_r-V(r,\delta_t)z_p .
$$
此处镜面可以移近到距离 $D/2$。以下先证对任意 $M'>0$
$$
   \sqrt D\,\|J_t(r)\|_\Theta
       \le C_{M'}\lambda^{\alpha/2}
                    \left[\lambda\sqrt{t/R}\,\eta_t+n^{-M'}\right].  \tag{3}
$$

## 反端附近的部分

以固定光滑截断取 $r$ 在半径 $C_3t$ 内的部分，允许外缘扩大一倍。取 $C_3$ 足够大，使剩下的部分处在[前侧传递](../arrival/front.md#结论)可用的距离。近区窗写成 $t^{5/2}R^{-3}k_t$，$k_t$ 为高度 $O(t^{-5/2})$ 的光滑体积窗，定标母窗的导数界一致。则六张距原点固定充分大倍数 $t$ 的整面上
$$
                         \|J_t(k_t)\|_\Theta\lesssim\eta_t .         \tag{4}
$$
这一步允许 $k_t$ 与 $p,\delta_t$ 同时重叠。事实上第一项的三枚腿为 $\sqrt t\,z_p,\ \bar z_{\delta_t}/\sqrt t,\ z_{k_t}$。扣掉的正是全部同侧二点收缩乘剩余一腿。用[单点三腿的整词平滑](../plateau/maximum.md#固定点与整词平滑)，对每一份先平移整词再展开两个光滑母窗，给所有含六阶或四阶累积量的分拆合计 $O(d_t)$ 的上界。两种内部收缩各自至多常数，后一种因
$|V(k_t,\delta_t)|/\sqrt t\lesssim1$，且收缩后的单腿平移平均仍是普通体积窗。纯二点配对回到平移前计算，同侧有内部收缩的配对逐一抵消。其余配对全部跨面，两枚 Laplace 腿总共付 $O(e_t^2)$，证得 (4)。由荷为一、[近反射到远反射](../../continuity/prediction.md#结论)，在所需远面上范数再乘 $C\sqrt{t/D}$。故近区对 (3) 左端的贡献至多 $C(t/R)^3\eta_t$。

## 不同方向的外块

其余各位置按最大坐标绝对值分到二进半径 $s$，其中 $C_3 t/2\le s\lesssim R$。每个壳再按最大坐标及其符号分为至多六块，破平手任意。每块窗写成
$$
                 s^{5/2}R^{-3} k_s,\qquad
                 \|k_s\|_\infty\lesssim s^{-5/2}.
$$
$k_s$ 支在 $a\cdot y\ge c s,\ |y|\le C_4 s$，$a$ 为一个带号坐标方向。对 $H_t z_{k_s}$，在此方向距原点充分大固定倍数 $s$ 以上的坐标整面上，按[前侧传递 (1)](../arrival/front.md#结论)，反射范数至多
$$
      C x\,\ell(x),\qquad
               x=\eta_t\sqrt{t/s},\qquad
                      \ell(x)=\sqrt{1+\log(2+\log_+(1/x))}.
$$
所有六个方向的反射范数另有平凡常数上界。取绝对值后把 $p,\delta_t$ 写成 $\sqrt s\,p,|\delta_t|/\sqrt s$，总质量各至多 $C\sqrt s$。不同组的二点付常数，同组只有 $V(p,|\delta_t|)\lesssim1$ 及 $V(|k_s|,|\delta_t|/\sqrt s)\lesssim1$，可按[同号逐行比较](../plateau/planar.md#每条腿的对数费用)估计。$H_t$ 的确定项亦有界。

现在用[两次格点镜射 (3)](turn.md#对数长的距离比)。即使 $a$ 与所需方向相反，(2) 仍给出
$$
                \|H_t z_{k_s}\|_\Theta
                         \le C_{M'}(x\ell(x)+n^{-M'}).
$$
另一收缩满足
$$
      |V(k_s,\delta_t)|\lesssim\sqrt s\,(t/s)\,\eta_t,\qquad
               \|z_p\|_\Theta\lesssim D^{-1/2}.
$$
第一式将 $\bar z_{\delta_t}/\sqrt t$ 在六个方向的 $t$ 级反射范数 $O(e_t)$ 传到 $s$ 级，得 $O(\sqrt{t/s}\,e_t)$，再在两支撑之间使用反射 Cauchy 及 $k_s$ 的常数反射范数。故该收缩的费用至多 $C x$。由 $x\ell(x)\le C_{M'}(\lambda x+n^{-M'})$，乘回 $\sqrt D s^{5/2}/R^3$，再对 $s\lesssim R$ 按几何比求和，得到 (3)。

## 净一荷记录上的最大值

令 $J(r)=\sum_{u\le t<b} J_t(r)$。对 (3) 求和，以 $(t/b)^{1/2}$ 加权作 Cauchy，用 (2) 及充分大的 $M'$，得
$$
      D\|J(r)\|_\Theta^2
           \lesssim_M \lambda^{\alpha+2}(b/R)\widehat\eta_b^2+n^{-M}
           \lesssim_M (b/D)^{1/8}\widehat\eta_b^2+n^{-M}
                     =:\mathcal R .
                                                                    \tag{5}
$$
最后一次比较可先用
$\lambda^{\alpha+2}(b/R)\lesssim(b/R)^{1/4}$，再用 $R/b\gtrsim D/R$。选择一份由[整体平移](../plateau/spread.md#整体平移)产生的概率 $\mu(x)\le C R^{-3}$，支在半径 $R/100$ 的小盒内，使
$$
                  \|Y\|_\Theta
                    \lesssim\left\|\sum_x\mu(x)\tau_x Y\right\|_\Theta .
$$
尽管镜距为 $D$，平移乘子的证明只要求在支撑与镜面之间留出所选平移长度的固定倍数，故常数与 $D/R$ 无关。取非负光滑母窗的 $r$ 满足
$\sum_x\mu(x)\tau_x p\le r$，由高度界即可。记
$$
      P_x=\sqrt D\,\tau_xp,\qquad q=\sqrt D\,r,\qquad
                       f_x=D^{-1/2}\tau_x\delta .
$$
在相应的[净一荷记录](../arrival/triple.md#净一荷记录的有限图不等式)上，以 $P_x,q,f_x$ 为两正一负窗，取
$v=V(P_x,f_x)$、$u'=V(q,f_x)$ 作[双收缩修正](../arrival/triple.md#风险项中的普通二点可以先扣掉)。其 $T_x^\circ$ 就是
$$
               \sqrt D\,\tau_x J(\tau_{-x}r)
$$
的单侧积分。于是
$$
       \limsup_{\rm 盒长\to\infty}\int
                \max_{x\in\operatorname{supp}\mu}|T_x^\circ|^2\,d\omega
                                            \lesssim_M \mathcal R .  \tag{6}
$$
具体按[三方向格步差](../plateau/maximum.md#三个方向的差分)，每次对 $x$ 差分时，整词平移差在镜面附近的空带中给 $O(D^{-1})$，另一项只对 $\tau_{-x}r$ 差分，乘 $R$ 后仍有相同的定标母窗界。后一项允许带号，(5) 已处理。各方向至多一次差分，始终可保留 $D/2$ 的间隙，故 $\beta\in\{0,1\}^3$ 时差分平方的缝积分上极限至多 $C R^{-2|\beta|}\mathcal R$。在边长与 $R$ 可比的盒上用所引页的格区间最大值估计，得 (6)。先固定全部尺度和位置表，因此可在有限周期图上做缝计算，再对有限个反射平方取极限。

## 合并

同一净一荷记录的不等式给
$$
    \left|\sum_x\mu(x) B_x^\circ\right|^2
         \le 16\max_x |T_x^\circ|^2
                        -4\sum_x\mu(x)m(P_x) C_x^\circ ,
$$
其中 $B_x^\circ$ 为 $\sqrt D\,\tau_x Y$ 的单侧积分。按[一次正源变化](mixed.md#一次正源变化不需要平滑根自身的平方)，取负端 $h=\theta P_x$，$\theta$ 只作位置镜射，积分后最后一项逐个 $x$ 的绝对值至多
$$
         C\left[S_{P_x}(f_x,f_x)+S(P_x,q;f_x,f_x)\right]
                     \lesssim S_p(\delta,\delta)
                              +(b/D)^{1/8}\widehat\eta_b^2 .
$$
确实 $V(P_x,h)$ 和 $V(q,h)$ 由间隙及总质量有界。第一项的尺度因子完全相消，第二项移回 $x=0$，用[四阶混合项 (2)](mixed.md#结论)及 (2) 即可。合并 (6) 和整体平移下界，证明 (1)。

## 交叉项

若 $s\ge r\ge C' b\log^\kappa(2+n)$，采用[两区间通量比较](flux.md#结论)的 $\mathcal E(r,s)$，则
$$
   \boxed{\quad
    |S_p(\delta,w_s-w_r)|
       \lesssim_M
          \sqrt{S_p(\delta,\delta)
                  +(b/r)^{1/8}\widehat\eta_b^2+n^{-M}}\,
                           \sqrt{\mathcal E(r,s)} .
          \quad}                                                    \tag{7}
$$
确实左侧等于 $|\langle Y(\bar z_{w_s}-\bar z_{w_r})\rangle|/2$。把 (1) 用于距原点至少 $r/8$ 的所有六方向镜面，余下按所引通量正矩阵及球壳比较即可。若左边改作 $q_p$ 的内积，则右侧第一根号中的 $S_p(\delta,\delta)$ 换成 $q_p(\delta)^2$，另用单独二点的通量界。

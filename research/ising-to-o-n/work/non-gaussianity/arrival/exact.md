# 保留原筛选可完全去掉镜侧平滑的加性费用

**研究推导，待复核。** 沿用[筛选最大值](../summable/collar.md)的三维最近邻零场铁磁单位球面，固定有限 $N\ge2$，取[偶周期磁化率端点](../../continuity/endpoint.md#定理)的平移不变极限态，先取热力学极限。改动在于把单侧筛选拆成一半最大值、一半条件 Cauchy。这样不需要比较镜侧真点与平滑后的差。

## 结论

在[任意固定阶的镜侧平滑 (1)](../summable/collar.md#结论)中，$P,Q$ 两枚盒内根均为任意概率。允许任意实有界筛选 $h$。记
$$
           U_h=t L_h z_P z_Q\prod_{i=1}^m Z_i ,
$$
各 $Z_i$ 是正或负荷的非负普通体积窗，高度至多 $Ct^{-5/2}$，$m$ 任意固定。内盒缝和这些窗在同侧，离所取半整坐标镜面 $\Theta_d$ 有固定比例的 $t$ 间隙，所有窗离内盒也有固定比例间隙。则
$$
   \boxed{\qquad
       \|U_h\|_{\Theta_d}^2
          \lesssim
         \left\langle U_{h^2}
                      \prod_{i=1}^{m+2}\widetilde Z_i\right\rangle .
         \qquad}                                                    \tag{1}
$$
镜侧取各窗和两个内根的镜像在固定小比例邻域上高度为充分大固定倍数 $t^{-5/2}$ 的上包络，颜色均取共轭。对两枚内根取**共同一枚**普通包络，故其支撑须同时容纳两份镜像根。邻域的比例可任意小但固定，常数允许依赖该比例。整面时可先向内移半格再用正转移压缩。

## 两种方式分配同一份筛选

沿用[单张面上的两种权](../summable/collar.md#单张面上的两种权)。把面距从 $d$ 缩至 $d'\in[d-\rho t,d]$，常数 $\rho>0$ 足够小。以 $W$ 表示 (1) 右端的期望，对全部面距共用同一组稍宽的镜侧窗。置 $D(d')=\|U_h\|_{\Theta_{d'}}$。给定足够大的整数 $l\le\rho t$ 且 $d'-l\ge d-\rho t$，取[整词平移](../plateau/spread.md#整体平移) $x$ 的概率 $\mu(x)$，高度至多 $C l^{-3}$、支在半径 $l/4$ 内。于是
$$
          D(d')^2\lesssim
             \left\|\sum_x\mu(x)\tau_x U_h\right\|_{\Theta_{d'}}^2.
$$
在面 $d'$ 的半整缝记录 $\xi$ 固定时，记 $B_h(x)$ 为 $\tau_x U_h$ 的单侧积分。整个盒缝及筛选随之平移。用上横线表 $\mu$ 平均，$B_*=\max_x |B_h(x)|$ 取上述小盒内的最大值。按[两份割缝的正性](../reconnect/screen.md#在两份反射词中都平均)，
$$
              |B_h(x)|^2\le B_{h^2}(x) B_1(x).
$$
令 $I_x=\sqrt t\,\tau_x(P+Q)/2$，以 $C_\xi$ 表将 $m$ 枚平移的普通腿都用共同上包络替换以后，留下两枚内根的对称型。取 $q$ 为正的普通窗，同时覆盖内根及平移支撑，取值至少 $t^{-5/2}$。置 $M_x=C_\xi(I_x,I_x)$，$N_0=C_\xi(q,q)$。则
$$
        B_1(x)\le2M_x,\qquad
        \sum_x\mu(x)\sqrt{M_x}\lesssim (t/l)^3\sqrt{N_0}.
$$
第二式按[逐缝二荷锥](../plateau/seamfield.md#每张缝的二荷锥)对 $C_\xi(I_x,I_y)\ge\sqrt{M_xM_y}$ 双重平均，再用 $\sum\mu(x)I_x\lesssim(t/l)^3 q$。普通腿都是固定的荷标签，所在扇区的剩余两根正好是二荷。

现在保留**带筛选**的最大值，
$$
 \begin{aligned}
       |\bar B_h|^2
        &\le B_* \left(\sum_x\mu(x)|B_h(x)|^{1/2}\right)^2\\
        &\le \sqrt2 B_*
                   \left(\sum_x\mu(x)B_{h^2}(x)^{1/4}M_x^{1/4}\right)^2\\
        &\lesssim (t/l)^3 B_* \sqrt{\bar B_{h^2}N_0}.
 \end{aligned}                                                       \tag{2}
$$
末步按指数 $4,2,4$ 对三因子作 Hölder，第三因子为一。没有分别截去小 $N_0$ 的记录。

先在有限图积分后取热力学上极限。按[整词最大值 (5)](../summable/collar.md#两个最大值的证明)，$\|B_*\|_2\lesssim D(d'-l)$。该证明只用整词转移差分，对任意有界筛选的标量倍数保持，常数不依赖其上确界。另一方面 $\int\bar B_{h^2} N_0\le C W$，只须粘回原图，将保留筛选的一侧移回原点，镜侧用共同包络支配。故 (2) 给
$$
                   D(d')^2\lesssim(t/l)^3 D(d'-l)\sqrt W .          \tag{3}
$$

## 最末一格也保留权

令 $d_0=d$，$l_j=\lfloor \rho t\,2^{-j-2}\rfloor$，$d_{j+1}=d_j-l_j$，至 $l_j$ 小于固定下限时停在 $j=k$。按 (3) 与 Young，
$$
              D(d_j)^2\le2^{-12} D(d_{j+1})^2+C_\rho 2^{6j}W .
$$
末级直接在面 $d_k$ 使用 $x=0$ 的条件 Cauchy。由 $I_0\le C t^3 q$，有
$|B_h(0)|^2\le C t^6 B_{h^2}(0)N_0$。粘回后仍用同一 $W$，即 $D(d_k)^2\le C t^6 W$。因 $2^k\asymp_\rho t$，乘权求和即给 (1)。这一末项的处理使结论在取任意有界筛选对偶时也没有加性残差。

## 两级通量中的真点

由 (1)，[第一次带内转移 (2)](slab.md#让三枚正腿共用一张窗)和[第二次带内转移 (1)](../plateau/stair.md#两枚同号近窗)都可删去 $Q$ 的高度要求。逐次将原证明中镜侧根的平移支配换成 (1)，镜侧两份根都可放在指定的小帽。选择 $\rho$ 和平滑包络邻域充分小，使各次反射的几何间隙仍在即可。这里零和的差腿仍由带内算子处理，(1) 只用在尚未移过且非负的普通腿上。作用于任意固定层的正窗时亦然。

## 两枚任意内根的正部

沿用[两级通量](amplify.md#结论)的 $R_0,R,r,s,D,U,W,b_r,b_s,\mathcal E$。本节 $P,P'$ 都是盒内任意非负格点概率。取一枚支于 $|x|\le R_0/1000$、高度至多 $C R_0^{-3}$ 的非负概率窗 $Q$ 作参考，可取盒外的点。置
$$
          \gamma=\mathcal E(r,s)+b_r+b_s+S_Q(W,W),\qquad
                           \delta=S_{P+P'}(D,D).
$$
则对所有 $L\ge1$，
$$
 \boxed{\quad
       \int A(P,P') B(D,D)_+\,d\omega
          \lesssim L\gamma+
                        \frac{\sqrt\gamma+\delta}{L}.
       \quad}                                                       \tag{4}
$$
特别 $L=\gamma^{-1/4}$ 在 $\gamma\le1$ 时给 $C(\gamma^{3/4}+\gamma^{1/4}\delta)$。$P=P'$ 时 $\delta=4S_P(D,D)$，也可直接改用 $S_P(D,D)$。

由上一节，[两层转移 (2)](amplify.md#共用一串旧标签的两个转移估计)在 $A(P,P')$ 下成立。该页 (3)–(5)、(8) 是逐记录的代数式，$L_i$ 所用逐对抽取对两个真点仍有界。只须把 (7) 的有号积分改为
$$
      \left|\langle z_P z_{P'} z_{J_0}\bar z_G\bar z_D^2\rangle\right|
                               \lesssim\delta+\gamma .             \tag{5}
$$
为此取 $p=xP+yP'+wJ_0$，其中 $x,y,w\in\{0,1,2,3\}$。因各对非负根对应的 $S(\cdot,\cdot;D,D)$ 取值非负，仅含 $P,P'$ 的部分至多 $9\delta$。含 $J_0$ 的项由[一枚真根的平移平均 (6)](amplify.md#一枚真根的平移平均)至多 $C\gamma$。该证明只需 $Q$ 是原图中的参考窗，未要求它位于内盒。另有 $V(p,D)^2\lesssim\gamma$ 及 $V(p,G)\lesssim1$，由一次通量和体积高度。故[固定正源的高阶界 (2)](../reconnect/trace.md#只用非负的固定正荷源)给
$$
       |\langle z_p^3\bar z_G\bar z_D^2\rangle|
            \lesssim [V(p,D)^2+S_p(D,D)] V(p,G)
            \lesssim\delta+\gamma .
$$
插值取 $xyw$ 项即得 (5)。照[两次分层](amplify.md#先分第二层)取 $T=\gamma^{-1/2}$，第二层的 $Y$ 绝对积分上界变为 $C(\sqrt\gamma+\delta)$，再按第一层的三个事件即得 (4)。$\gamma>1$ 时直接用逐对抽取。

(4) 控制的是正部。对两枚真点，$B(D,D)$ 的有号积分本身含有 $S(P,P';D,D)$，所以直接用 (4) 尚不能消去负部的主项。

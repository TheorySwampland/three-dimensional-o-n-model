# 直通路的占据小量可以保留到一张镜像削弱图

**条件推导，待复核。** 用[确定小盒削弱](defect.md)的条件和记号。$b_R^2=C(2x-2y)$，$\Gamma_R=R^3 b_R$，三荷纪录上界的幂记为 $\lambda$，即 $c_l/c_R\le C_0(R/l)^\lambda$ 对 $l\le R$ 成立。设 $\lambda>d=D_2$。

给定 $\eta>0$，可以把该文的 $p$ 选成同时具有下列性质，
$$
 \begin{aligned}
    &\limsup_R D_t(p)/D(p)\le C_\eta t^{-(\lambda-d+\eta)}
                                                 &&(0<t<1/8),      \tag{1}\\
    &\sup_{w\in RK} C_{p\,\theta p}(x+y-2w)
                           =o_K\!\left(b_R D(p)^2\right)
             &&(K\Subset\mathbb R^3\setminus\{0,e_1\}).           \tag{2}
 \end{aligned}
$$
从而在镜像对称图上按 $G_{p\,\theta p}(x,y)$ 归一的普通桥，对上述每个 $K$，
$$
            E_{xy}^{p\,\theta p} N_{RK}=o_K(\Gamma_R),             \tag{3}
$$
$N_{RK}$ 是起点在 $RK$ 的实际步数。单凭[普通磁核的小量](defect.md)和 Wick 只能用较大的 $R^3 g_R$ 代替 (3) 中的 $\Gamma_R$。这里将[含两处三荷的切口](../pole/thin.md)移到一张确定图，两端都只用一枚普通腿。

## 内半径的选择

在[两路第一荷 (1)](pairing.md#两条本端配对留下的第一荷)取半径 $\lfloor tR\rfloor$，$t<1/8$。改用长度单位 $R'=tR$，$s'=s/t$，将该文中的 $a$ 换成 $a_{\lfloor tR\rfloor}$，$c$ 换成 $t^{-\lambda}c_R$。所有上界的常数可对 $t$ 一致，先固定 $t$ 再取 $s$ 充分小，最后送 $R$。说明涉及三荷的地方。

* [根闭迹递推](spare.md#递推)只用向内的三荷上界，取 $t^{-\lambda}c_R$ 作外尺度上盖即可。
* 在[近团反射 (3)](pairing.md#三荷与一两枚反号普通腿)中，固定 $t,s$ 后三荷对三枚普通腿仍是小量。两处三荷的镜像中心距离 $\asymp tR$，这里只需坐标反射。用多端分解，近团反射平方至多付
$$
              C c_R^2 t^{-2\lambda}
                    \frac{b_{\lfloor sR\rfloor}^2}
                         {b_{\lfloor tR\rfloor}^2}
                         a_{\lfloor sR\rfloor}^4 .
$$
确实先将镜像三荷二点按纪录界控制，除以相应二荷二点，再对剩余两处二荷和四枚普通腿用各自半径 $sR/10$ 的全正上界。这仍是原证明在 $R',s'$ 的单位，吸收只要求 $s'$ 充分小。

由[两份本端路径](defect.md#两份独立的本端路径)的 $\nu$ 定义，得到
$$
        \limsup_R E_\nu \frac{D_t(p)}{D(p)}
             \le C \frac{ t^{-\lambda} t^{-2h} (s/t)^{-d-2h}}
                             {s^{-d-2h}}
             =C t^{d-\lambda}.                                    \tag{4}
$$
故对 $t=2^{-j},\ j\ge4$ 可用 $C_\eta t^{-(\lambda-d+\eta)}$ 作截断，使例外概率之和任意小。有限多项同时取时先选足够小的 $s,\kappa$。单调性补齐其它 $t$。

## 两份独立削弱的同号项

对 $w\in RK$ 置
$$
       B_w(p,q)=\frac{Z_{p\,\theta q}Z}{Z_p Z_{\theta q}}
                 \frac{C_{p\,\theta q}(x+y-2w)}
                             {D(p)D(q)b_R}\ge0 .
$$
$\kappa$ 充分小，使 $w$ 避开两端局限盒。$p,q$ 按 $\nu$ 独立取，积分时两枚 $D$ 消去。按[两处的真空比](defect.md#两份独立的本端路径)合回两团近路，在 $y$ 团将原腿全部共轭。再放开配对和局限要求，有
$$
           E_{\nu\otimes\nu} B_w(p,q)
               \le \frac{C(3x+3y-U-V-2w)}{J^2 b_R}\longrightarrow0. \tag{5}
$$
因 $J\asymp c_R a_R^2s^{-d-2h}$，两枚真三荷同号，用[分离核分解 (2)](../pole/factor.md#任意多端的分解)即得。固定充分小的 $s,\kappa$ 后收敛对 $w$ 一致。尚不能据此直接取 $q=p$。

## 在较远壳上的一致有限维逼近

固定小的 $\rho>0$，使 $K$ 离开两端至少 $100\rho$，两端也相隔至少 $100\rho$。沿 $\kappa\to0$ 的选取令每份 $p,q$ 暂满足
$$
                       D_\rho(p)/D(p),\ D_\rho(q)/D(q)\le M,
$$
$M$ 固定。置
$$
    f_p(X)= E_p[p_x z_x\mid X]/D(p),\qquad
    X=s_{x+\partial Q_{\lfloor\rho R\rfloor}} .
$$
由全正比较 $|f_p|\le M$。在 $w$ 处也取同半径壳，条件均值 $g_w=E[\bar z_w^2\mid s_{w+\partial Q_{\lfloor\rho R\rfloor}}]/b_R$ 满足 $|g_w|\le C_\rho$，见[二荷上界](../crown.md)。因此
$$
                  B_w(p,q)=E[f_p(X) f_q(\theta X) g_w]+o(1) .       \tag{6}
$$
右边取未改动的全格态，$\theta X$ 表读镜像壳后反射回来，不取共轭。精确式先用 $p\,\theta q$ 自身的壳律，乘左侧配分比。由[远处小盒改变](pair.md#从面片到整平面)，在三个壳上改用原图的总变差代价趋零，配分比也趋一。确实该比较的对数上盖只需控制被改动的 $\kappa R$ 盒到远处的扭转，按[小接线](pin.md)为 $O_\rho(\kappa^\alpha)$，$\alpha>0$，可预先任意削弱另一盒。这些误差对 $w,p,q$ 一致。令 $\kappa R\to\infty$ 即可。

令 $T$ 为原图下从 $X$ 到半径 $\lfloor2\rho R\rfloor$ 壳 $Y$ 的条件期望算子。则 $T f_p$ 在 $L^1(\mathcal L(Y))$ 中对每个 $\delta>0$ 有大小至多 $N_{\rho,M,\delta}$ 的 $\delta$ 网，网点可随 $R$ 变化。事实上在两壳之间切开，[分隔删边](pair.md#反向比较的方向)给联合密度相对于两个新边缘 $q_X\otimes q_Y$ 以常数为上界。这个核从 $L^2(q_X)$ 到 $L^2(q_Y)$ 有一致 Hilbert–Schmidt 界。截到前 $n$ 个奇异值的误差至多 $C M/\sqrt n$，再在有限维球内取网。该逼近控制输出相对于 $q_Y$ 的一阶密度误差，恰等于原图上预测值的 $L^1$ 误差。由最近邻分隔，(6) 中两枚 $f$ 都可换为 $Tf$。故能将所取 $p$ 分成有界多个类，使同类 $p,q$ 有
$$
            \sup_{w\in RK}|B_w(p,p)-B_w(p,q)|
                         \le C_\rho M\delta+o(1).                   \tag{7}
$$
同一分类适用于所有 $w$。

## 回到对角

在每个类内，$B_w(p,q)$ 对 $p,q$ 任一项的改动都满足 (7) 的界。先丢弃 $\nu$ 质量小于 $\epsilon/N_{\rho,M,\delta}$ 的类，总损失不超过 $\epsilon$。余下的每一类中，按 (5) 非负性，$B_w$ 的条件乘积平均至多为 $(N_{\rho,M,\delta}/\epsilon)^2 E_{\nu\otimes\nu} B_w$。故 (7) 给同一类所有 $p$ 的 $\sup_w B_w(p,p)$ 上界。

将上述过程用于一列穷竭紧环，连同 (4) 的截断、[确定削弱的对角非退化及单点小量](defect.md#从平均到整片)逐次选取。每一步先固定要用的有限个紧环和半径以及误差门槛，选 $\delta$ 使 (7) 的首项满足门槛，再选 $\kappa,s$ 和充分大的 $R$。所去掉的概率合计可小于对角非退化的固定成功概率。配分比不小于一，故得 (1)、(2)。由[普通桥单访及到达数 (6)](../../large-charge/twotrail.md#单点次数与访问概率)，(2) 逐点求和再除以 $G_{p\,\theta p}(x,y)\gtrsim D(p)^2$ 即证 (3)。

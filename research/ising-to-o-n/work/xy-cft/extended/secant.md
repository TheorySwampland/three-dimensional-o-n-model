# 两时刻在同一驻定图上的高阶相对割线

**研究推导，待复核。** 固定 $1<\rho<\infty,\ a\ge4$，取[两个实际时刻的窗口 (1)](polar.md#两个实际时刻共用一端正驻定律的次数运算)。两条实际链同用一步规则，允许来自不同访问。正驻定律 $p=p_z$ 在窗口内固定，亦可只为这对时刻选取。$d$ 是两端到 $p$ 的混合距离上盖，$\delta$ 是二者互距的上盖，按约定 $d^{m_0}\le\delta\le d$，$m_0>1$ 可任意预定。两种上盖允许同一小折扣。不限制物理荷。

## 结论

取 $L=\log(e/d)$，$y_j^i=(q_j^i-p)\mathbf F$，$u_j^i=y_{j+1}^i-y_j^i$，$\Delta$ 按一减二。给定 $N\ge1$，$C_f,\epsilon,\eta>0$，可用充分大固定倍 $L$ 的外窗、充分小固定折扣及共同实邻域，使 $|j|\le C_f L$ 时
$$
 \boxed{\begin{aligned}
  |\Delta u_j-\Delta(\mathcal F_z^{[N]}(y_j))|
       &\le C\big((|y_j^1|+|y_j^2|)^N |\Delta y_j|
                                      +\delta d^{\rho-1-\epsilon}\big),\\
  |(\Delta q_j)f-\Delta(\mathcal Q_z^{[N]}(y_j))f|
       &\le C(1+n)^C\|f\|_\infty
         \big((|y_j^1|+|y_j^2|)^N|\Delta y_j|
                                      +\delta d^{\rho-1-\epsilon}\big),\\
   |\Delta y_j|&\le C e^{\eta|j|}|\Delta y_0|
                                      +C\delta d^{\rho-1-\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
第二行对所有半宽 $n$ 的柱统一。$\mathcal F_z,\mathcal Q_z$ 用[同一驻定图](homolog.md#归一到固定柱)，上标为截断。取 $N\ge\rho$ 并再减小折扣，可在前两行只保留最后一项。特别即使 $\delta$ 比 $d$ 很小，误差仍较 $\delta$ 有 $d$ 的严格正幂。不要求实际端的最高矩没有稀有峰。证明使用[单侧驻定上盖](../analytic/positivepeak.md)，不使用反方向的同类上盖。

## 两端同时作横向回代

取整数 $K\ge\max(N,\rho)$。$H_j^i,c_j^i$ 为[共同选择的代表 (1)](partner.md#代表可以在比较前固定)。先假设在当前窗有 $\Delta c_j=\mathcal D_1^0(e)$，$\delta\le e\le d$。用[单一端的次数](degree.md#次数的含义)和[互距次数](polar.md#只对一份输入付互距)。记 $W,T,Q$ 为[势投影坐标](homolog.md#在势投影坐标求解)中的三份 $K$ 次多项式。断言
$$
 \begin{array}{ll}
    H_j^i\equiv W(c_j^i)+Y_j^i,&
        Y_j^i=\mathcal O_\infty,\qquad\Delta Y_j=\mathcal D_\infty(e),\\
    c_{j+1}^i=T(c_j^i)+r_j^i,&
        r_j^i=\mathcal O_\infty^0,\qquad \Delta r_j=\mathcal D_\infty^0(e),\\
    \widehat q_j^i=Q(c_j^i)+D_j^i,&
        D_j^i=\mathcal O_\infty^*,\qquad\Delta D_j=\mathcal D_\infty^*(e).
 \end{array}                                                       \tag{2}
$$
每次允许删两端一段固定倍 $L$。以下把同时有第 $k$ 次的单份与互距估计简称为达到 $k$ 次。

先取 $Y_j^i=H_j^i-W(c_j^i)$，居中且 $J_cY_j^i=0$。由[两时刻的势分解](partner.md#代表可以在比较前固定)达到一次。已知达到 $k$ 次时，用[实际一步 (2)–(3)](partner.md#两向一步)和形式方程得
$$
        H_{j+1}^i\equiv W(T(c_j^i))+\mathcal P Y_j^i+R_j^i ,
$$
$R_j^i$ 达到 $k+1$ 次。确实每份非线性差中至少有一枚 $Y_j^i$ 和一枚其它一次以上的插入。在两端相减时只变化其中一枚。若变化落在其余某个槽，未动的 $Y$ 仍作 $k$ 次输入。用[互距预算](polar.md#只对一份输入付互距)即达 $k+1$ 次。每份截断的纯多项式尾本来就达到 $K+1$ 次。取 $J_c$ 即得 $r_j$ 达到 $k+1$ 次。因此
$$
   Y_{j+1}^i=\mathcal P Y_j^i+\widetilde R_j^i+N_j^i,\qquad
              N_j^i\equiv0,\quad J N_j^i=0
$$
可使 $\widetilde R$ 同样达到 $k+1$ 次。这里 $W(T(c_j^i))-W(c_{j+1}^i)$ 的差也只须改动一槽，要么取 $\Delta r_j$，要么保留原 $r_j^i$。

对各端同时用[横向回代](model.md#横向回代)，先以未来低带回代及过去高带传递选择新代表。两端的长度一致，算子及投影完全相同。因此两端相减后的新代表就是先作差再按同一谱尾选取的代表。各初项传输指数压到 $d^A$，$A>m_0+\rho$，每次预留所需的有限个矩余量即可。不必给两端平移差原函数之差估互距。逐轮得到 (2) 前两行。

对泛函，初值达到一次，由[截断概率的读取 (3)](polar.md#截断概率的实际读取)。与[单端反向回代](model.md#反向回代)相同，
$$
     D_j^i=D_{j+1}^i\mathcal L+
       D_{j+1}^i\left([\mathscr L(W(\cdot))]_{\le K}(c_j^i)-\mathcal L\right)
                       +S_j^i
$$
且 $S$ 达到无穷次。括号内有至少一份 $c_j^i$，两端相减时同样只改一槽。故 $D$ 已达到 $k$ 次时第二项达到 $k+1$ 次。对第一项再以同一 $\mathcal L$ 从未来回代，去掉末端项，逐轮即得 (2)。对偶相减时只在大于 $\rho'$ 的测试矩中使用谱尾，单份可在任意大于一的矩中使用，均可预留有限次严格间隙。

## 检测把预估的差降回真实互距

在固定柱上用[读取 (3)](polar.md#截断概率的实际读取)撤去保护。在 (2) 取测试矩充分大，得
$$
        \Delta y_j=\Phi(c_j^1)-\Phi(c_j^2)+\mathcal D_\infty^0(e)
               =J_z^x\Delta c_j+\mathcal D_2^0(e).
$$
$J_z^x$ 有共同逆界，且 $|\Delta y_j|\le C\delta e^{\lambda |j|}$。设 $\gamma=\min(1,\rho-1)/3$。从 $e=d$ 开始，每轮将 $e$ 换成
$$
                            \max(\delta,d^\gamma e).
$$
上式给下一轮所需的 $\Delta c_j=\mathcal D_1^0(e_{\rm new})$，因原二次估计的幂严格大于 $\gamma$，折扣亦可先留任意余量。至多 $1+\lceil(m_0-1)/\gamma\rceil$ 轮后即可用 $e=\delta$。各轮重取的 $H$ 即使有变化，$c_j^i$ 始终由同一份 $V_j^i$ 在[一侧保护](polar.md#势只用一侧的保护)下定义。故只须统一选取最外窗和有限多个目标，无须放大互距的比较时间至超过固定倍 $L$。

## 换回真实柱

用 $e=\delta$ 的 (2)。按[有限阶逆换元](homolog.md#归一到固定柱)，在各端 $c_j^i=[\Phi^{-1}]_{\le K}(y_j^i)+\mathcal O_\infty^0$，两端余项之差为 $\mathcal D_\infty^0(\delta)$。具体将 $y_j^i=\Phi(c_j^i)+E^i$ 代入多项式，含 $E$ 的项保留无穷次，纯代入的截断误差至少有 $K+1$ 个 $c$。故差中任改一枚都有所需预算。对 (2) 其余两行也同理，固定测试矩取足够大，有限柱用 (3) 再撤去保护。得到 (1) 的前两行至 $K$ 次且只余 $\delta d^{\rho-1-\epsilon}$。降至 $N$ 次时，对各个 $N+1$ 次以上的多项式用一次差及[系数界 (5)](homolog.md#归一到固定柱)即可。

在 $K$ 次的第一行，$D\mathcal F_z(0)\to0$，较高次系数共同有界，因而
$$
       |\Delta y_{j\pm1}|\le e^\nu|\Delta y_j|
                           +C\delta d^{\rho-1-\epsilon/2}.
$$
取 $\nu<\eta$ 且 $\nu C_f<\epsilon/4$，向两侧计算即得末行。上述全部估计先要求 (1) 中任意小的严格损失，最后才选共同实参数球和折扣。这里两端只与一份正驻定参照比较，不必由单一磁聚点自己的谱来估计两份实际端的全物理行。

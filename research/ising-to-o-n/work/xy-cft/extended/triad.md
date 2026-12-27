# 三次单根的空环只需标量级数

**条件推导，待复核。** 使用[三次速度方程](history.md#结论)及其谱前提，即只在基点 $P$ 要求非磁物理荷的底能均严格大于三。再设对称磁三次层为一维，取实单位态 $e$。令 $v$ 用该基作实数读取，$d=D_*$，$b=\log B$。依旧用全标量模板，包括真空行，取
$$
 z_t=B^{3+d(t)},\quad H(t,z)=C(t)-M(t,z),\quad
 w_t=C(t)^{-1}p_0 V_t,\qquad
        H(t,z_t)w_t=0,\quad
        \ell_t H(t,z_t)=0,\quad -\ell_t z_t H_z(t,z_t)w_t=1 .
$$
$p_0 V_t$ 取[全序列的中心同构](../copy/center.md#中间空间的矩阵恰由低能围道给出)的首项，未投到商空间。

## 结论

[实际四点变分公式](../copy/correct.md#结论)在此仍成立。有实际局部绝对连续的 $\widetilde d,c_*$ 使
$$
 \boxed{\begin{aligned}
      \widetilde d&=d+O(a),\qquad
                c_*=4\pi\langle e(0)e(e_1)e(\infty)\rangle_P+o(1),\\
      v'&=-\widetilde d v+O(a^2),\qquad
           \widetilde d'=-c_* v+O(a^2).
 \end{aligned}}                                                       \tag{1}
$$
若自三点数为零，还有
$$
 \boxed{\qquad
         c_*'=4\pi I(e_1)v+o(a),\qquad
        I(e_1)=\operatorname{Fp}\int
              \langle e(0)e(e_1)e(\infty)e(x)\rangle_P\,d^3x .
               \qquad}                                              \tag{2}
$$
$\operatorname{Fp}$ 按[三个球孔](../copy/subtraction.md#四点数)取值。此处的主要问题是普通消元幂仅略大于三，不能按四次梯度的次数给第三臂求和。

## 修正根及分数步

用 $S=\{64/B\le|y|<64\}$ 和 $\epsilon=B^{-2}$，令 $F_q^{\rm in},G_p^{\rm out},J_{pq},J$ 均按[实际空环](../copy/empty.md#空环)计算。按[直接保留转移的接触估计 (4)](contact.md#无穷远及截断)，该处的 $I_{pq},J_{pq}$ 上盖可用
$$
                   C a(t) B^{-(3+5\delta)(p+q)} .
$$
故该文[改时刻原点及消掉两端](../copy/empty.md#复原根的导数)的积分 $P_0(t,z)$、$\partial_z P_0$ 在 $|z|\le B^{3+2\delta}$ 上均为 $O(a)$。所用三处余量为标号平移付 $B^{\nu q}$，时差积分付 $qb$，截断外 $p+q\ge N(t)/64$ 后仍有 $B^{-\delta N(t)/64}=O(\sigma^2)$。对 $M^--M$ 同样由导数上盖时间积分给 $O(a)$，因 $\nu$ 已取充分小。其它都是有限项代数恒等式，故
$$
           \widetilde d=d-b^{-1}\ell_t P_0(t,z_t)w_t,
          \qquad \widetilde d'=-b^{-1}\ell_t J(t,z_t)w_t+O(a^2).
                                                                    \tag{3}
$$

用[梯度递推 (5)](history.md#不升高能带的精确恒等式)的分数末端外行 $e^{3s} G_{e^s R}^+$ 及[标量序列分解](history.md#标量谱坐标与时间平均)，$0\le s\le b$，有
$$
           u_*(t+s)=\chi_s(t) u_*(t)+O(a^2),\qquad
            \chi_s=1+o(1),\qquad \partial_t\chi_s=O(a).
$$
具体地将该末端读数的级数作用于 $V_t^+$，再取 $p_0V_t^+$ 的固定有界左逆。用 $t$ 的左逆代替 $t+s$ 的只付 $O(a^2)$。基点所读的是该三次态在改单位外行上的值，额外的 $e^{3s}$ 恰抵消。由[周期化加法亏损](../copy/empty.md#去掉一步内的平均)和补偿平均，$u_*(t)=v(t)+O(a^2)$。再用 (1) 的第一条速度方程，它已由[真实速度 (1)](history.md#结论)和 $\widetilde d-d=O(a)$ 得到，或直接用未修正的 $d$。按固定 $d(t)$ 变常数得
$$
    (C^+(t+s))^{-1}u(t+s)
           =e^{-s d(t)} w_t^+ v(t)
                   +O((1+|s|)^2 e^{3\nu|s|}a(t)^2),
              \quad |s|\le bN(t)/4.                                 \tag{4}
$$
$w_t^+$ 表非真空分量，确实 $C$ 为上三角分块，$p_0 V_t^+$ 恰为去掉真空后的首项。这里 $w_t$ 的真空分量不需估为二阶。

## 先平移整条第三臂

记 $N_{pqm}(t,y)$ 为[真实三端系数](../copy/triad.md#三份磁表)，带全部标量切分。将第三臂的**最终有号读数**作为一整体按 $y$ 平移，其内部各标量矩阵一概在格点原点取。若 $y=k/R$，这正是以 $k$ 为中心的实际消元。记 $\partial_{y_i}^{[R]}$ 为在 $y$ 上取步长 $1/R$ 的中心差商。置
$$
     t_m=t-(2+m)b,\qquad M_0=\lfloor N(t)/32\rfloor .
$$
当 $p+q\le N(t)/16$，$y=k/R\in S$ 时有
$$
 \begin{split}
     E[G_p^{\rm out}\mathcal V_{R;i}(k) F_q^{\rm in}]
       ={}&-\frac{\epsilon^{-3}}{3L_0^3}
            \sum_{m=1}^{M_0} B^{3m}
            (\partial_{y_i}^{[R]} N_{pqm})(t,y)
                \big(\cdot,\,[0,(C^+(t_m))^{-1}u(t_m)]\big)\\
       &+O\big(B^{-(3+6\delta)(p+q)}a(t)^2\big).
 \end{split}                                                        \tag{5}
$$
$[0,c]$ 表在非真空列上补真空坐标零。证明在第三臂从 $-1$ 逆排至 $-M_0$ 作[矢量消元](filter.md#同一组模板的两种消元)，和[原格递推的首次切开](history.md#不升高能带的精确恒等式)相同。无切分余项在半径 $\epsilon R$ 的 $m$ 至多 $C_B a(t)^2$，由[闭性尾 (2)–(3)](history.md#真实格点散度的闭性尾)在 $t-2b$ 处即得。它进入中央配对时，其余两臂的收缩全留，给所写的余项。若首次在 $-m$ 切开，该层尺度为 $\epsilon R B^{-m}$，将散度改为该层的给 $(\epsilon B^{-m})^{-4}$。将投影中的梯度按[恒等式 (4)](history.md#不升高能带的精确恒等式)穿过第三臂全部外层，所得恰为该层格差算子作用于最终的整份标量读数。因此在 $y$ 的差商前多出一份 $\epsilon B^{-m}$，合成 $\epsilon^{-3}B^{3m}$。换网误差同样有 $\zeta_R$ 的正幂，足以支付所有有限臂的粗费用。这证明 (5)。按第三臂的标量规则，真空制备在 $m=1$ 时为常数，$m>1$ 时首次消元即为零，所以在 (5) 可添加任意真空坐标。

现在对每一个固定 $p,q,m$ 先在 $k/R\in S$ 上求和，才将 (4) 代入。对任一双线性系数 $N=N_{pqm}$ 定义
$$
          \mathcal A(N)=-3\int_S N(y)\,d^3y
                       +\int_{\partial S}(y\cdot n)N(y)\,dS .
$$
有
$$
  \begin{aligned}
   R^{-3}\sum_{k/R\in S}\sum_i (k_i/R)\partial_{y_i}^{[R]}N(k/R)
        &=\mathcal A(N)+O\big(e^{C(p+q+m)}/R\big),\\
             \|\mathcal A(N)\|&\le C B^{-(3+6\delta)(p+q+m)} .
  \end{aligned}                                                      \tag{6}
$$
首式只用中心差、Riemann 和及分部积分。按[平移第三臂时的粗矩](../copy/triad.md#三臂上保留的收缩)，到两阶中心导数都只有所写的指数费用，足以控制边界格胞。次式用[未微分收缩 (4)](contact.md#无穷远及截断)，无需对位置导数另建绝对收敛界。真空坐标对 $\mathcal A(N)$ 的贡献也严格为零，因它在 $y$ 上常值。

于是以 $s=-(m+2)b$ 用 (4)，误差付 $C(1+m)^2 B^{3\nu(m+2)}a^2$ 乘 (6) 次式。将 $m$ 的截断、$J$ 的截断统一为 $\chi(32(p+q+m)/N(t))$，差只在总长至少 $N(t)/64$，仍有 $O(a^2)$ 的余量。代回 (3) 得
$$
 \begin{split}
    \widetilde d'&=-c_* v+O(a^2),\\
     c_*&=-\frac{\epsilon^{-3-d(t)}}{3bL_0^3}\,
          \mathcal A\big(\ell_t\,\mathbf N(t,\cdot;z_t,z_t,z_t)
                                                       (w_t,w_t)\big).
 \end{split}                                                        \tag{7}
$$
$\mathbf N$ 是按上述统一截断的三重正次幂级数。有限格步误差之和是 $O(e^{CN(t)}/R)$，故吸收在 $\sigma^2$ 中。第 $m$ 项的 $e^{-s d(t)}$ 分别给 $\epsilon^{-d(t)}$ 与 $B^{m d(t)}$，第三臂与其余两臂因此同用根 $z_t$。

## 取基点和一次变分

(7) 与[实际三点坐标 (1)、(5)](../copy/correct.md#对坐标取极限和变分)相同。它在 $|z_i|\le B^{3+2\delta}$ 只需三端系数的值与一次时间导数，按[接触保幂 (4)](contact.md#无穷远及截断)都有共同可和上盖，后者还可先除 $a(t)$。该文所用[不动三臂极点](../copy/tripod.md#在不动场上恰是三点数)和[四点变分的三次极点系数](../copy/fourpoint.md#三个极点系数)只要级数在严格大于 $B^3$ 的盘内有这些界即够。压缩固定外行时用 $G^0$ 和 $G^+$，低层行矩阵可逆，仍能把低于三的磁层精确消去。$G^+$ 的离散导数在每个固定项中趋于光滑平移导数，时间微分中显含模板的误差除以 $a$ 仍趋零。故不动场处被 $\mathcal A$ 作用的标量为
$$
          (\epsilon L_0)^3
              \langle e(0)e(e_1)e(\infty)\rangle_P |y|^{-3} .
$$
若自三点为零，沿 $v/a\to\lambda$ 的任意列，被积量的时间导数除以 $a$ 趋于 $\lambda(\epsilon L_0)^3 I(e_1)|y|^{-3}$。两端球面的通量相消，$\mathcal A(|y|^{-3})=-12\pi b$，得 (1)–(2)。

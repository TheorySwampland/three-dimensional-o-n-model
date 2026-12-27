# 真实格长的自三点坐标和四点变分

**条件推导，待复核。** 用[空环修正根](empty.md)、[真实第三臂](triad.md)。基点 $P$ 为伸缩不动磁聚点，物理等于磁，对称维三层由实单位态 $e$ 生成。$I=[l,r]$ 是一列晚期真实格长段，段上磁场一致趋向 $P$，仍按[截断约定](actual.md#一段访问上的光滑截断)在距两端趋于无穷处读取结论。以下 $c_P=4\pi\langle e(\infty)e(0)e(e_1)\rangle_P$，含球面积。

## 结论

置
$$
     \mathcal J(t,y)=\ell_t\,\mathbf N(t,y;z_t,z_t,z_t)(w_t,w_t),
$$
单根及左右向量如[空环](empty.md)，$b=\log B$，$\epsilon=B^{-2}$。定义
$$
        c_*(t)=-\frac{L_0^{-3}\epsilon^{-3-d(t)}}{3b}
                      \int_S y\cdot\nabla_y\mathcal J(t,y)\,d^3y .
                                                                    \tag{1}
$$
它是局部绝对连续的实际磁矩坐标。取[真实速度](history.md#局部连续速度) $v$，有
$$
 \boxed{\begin{aligned}
       &c_*(t)=c_P+o(1),\qquad \widetilde d(t)=d(t)+O(a),\\
       &v'=-\widetilde d\,v+O(a^2),\qquad
                      \widetilde d'=-c_*v+O(a^2).
 \end{aligned}}                                                     \tag{2}
$$

若 $c_P=0$，则
$$
 \boxed{\quad
        c_*'=\kappa_P v+o(a),\qquad
        \kappa_P=4\pi\operatorname{Fp}\int_{\mathbb R^3}
                  \langle e(0)e(e_1)e(\infty)e(x)\rangle_P\,d^3x .
       \quad}                                                       \tag{3}
$$
有限部分为[三个圆孔](subtraction.md#四点数)，完整与连通相同。无须两端是临界根或存在一条非平凡整轨。$a(t)\asymp|v(t)|+\sigma(t)$，其中 $\sigma(t)=e^{-t^{\xi/2}}+e^{-\nu\operatorname{dist}(t,\partial I)}$。导数式均在几乎处处使用。

## 在原格展开散度

先取 $p,q\ge1$，$p+q\le N(t)/16$，$y=k/R\in S$，$k$ 为真实格点。令 $t_m=t-(2+m)b$。以 $k$ 为中心在各半径 $\epsilon R B^{-m}$ 作[原格递推 (1)](history.md#固定末端读数)的展开，最后的外测换为另外两臂的配对。取 $M_0=\lfloor N(t)/32\rfloor$，对散度的第 $i$ 个分量有
$$
 \begin{split}
 E[G_p^{\rm out}\,\mathcal V_{R;i}(k)\,F_q^{\rm in}]
    ={}&-\frac{\epsilon^{-4}}{3L_0^3}
       \sum_{m=1}^{M_0} B^{4m} N_{pqm}(t,y)
                   (\,\cdot\,, C(t_m)^{-1}u_i(t_m))\\
        &+O(B^{-10(p+q)}a^2).
 \end{split}                                                        \tag{4}
$$


具体是[三臂中央配对](tripod.md#把实际迹换成第三条臂)的同一展开，在每张第三臂壁先放原格 $\mathcal V_R(k)$ 的预测，再用[各网距比较 (3)](stress.md#逐尺度的自由壁界)换成格长 $e^{t_m}$ 的读数乘 $\epsilon^{-4} B^{4m}$。归一 $u_i=-3 L_0^3 E[G\mathcal V_i]$，故有负号。比较误差由第三臂的已消元段及其余两臂共同收缩至多 $C B^{-16(p+q)}\zeta_R^\delta$，$\delta>0$ 固定。最内余项按 $m_{\lfloor e^{t_{M_0}}\rfloor}$ 至多 $C B^{-16(p+q)} B^{-(d_{\rm cut}-4-\nu)M_0}a$，因为只需再在中央配对处分开两输入盒。此即 (4)；$p+q+m<N(t)/8$ 保证所用长度均合格。

由[一步平均 (3)](empty.md#去掉一步内的平均)，
$$
  C(t_m)^{-1}u_i(t_m)=
          \epsilon^{-d(t)} B^{m d(t)}
                  C(t)^{-1} W_i(t)\,v(t)
                    +O((1+m)^2 B^{3\nu m}a(t)^2).
$$
$W_i,C^{-1}$ 的导数为 $O(a)$，故移动读数无需更大误差。代回 (4)，按[三臂界 (1)](triad.md#三份磁表)可将 $p,q,m$ 截断统一为 $\mathbf N$ 那一份，改变处只在总臂长 $\ge N(t)/64$。于是


$$
 \begin{aligned}
  \ell_t J(t,z_t)w_t
        =-\frac{\epsilon^{-4-d(t)}}{3L_0^3}\,v(t)\,
          R^{-3}\sum_{k/R\in S}\sum_i y_i\,
           \ell_t\mathbf N(t,y;z_t,z_t,B z_t)
                                      (w_t,C(t)^{-1}W_i)
                       +O(a^2),\quad y=k/R .
 \end{aligned}
$$
用[第三臂梯度公式 (3)](triad.md#对第三臂求平移导数)，和内的 $\ell_t\mathbf N$ 配对换成 $\epsilon\partial_{y_i}\mathcal J(t,y)$，误差乘 $v$ 为 $O(a^2)$。格步和换积分误差 $O(e^{C N(t)}/R)$，用模板二阶平移的粗费用及球壳边界计数即可。故
$$
                        b^{-1}\ell_t J(t,z_t)w_t
                                  =c_*(t)v(t)+O(a^2).
$$
[修正根 (1)](empty.md#空环)给第二行的后式，前式则由 $|v|\le C a$ 直接从原方程得到。

## 对坐标取极限和变分

对 (1) 中的积分恒用
$$
        \int_S y\cdot\nabla_y\mathcal J\,d^3y
       =-3\int_S\mathcal J\,d^3y+
             \int_{\partial S}(y\cdot n)\mathcal J\,dS .           \tag{5}
$$
所以时间求导毋须对动窗再取空间导数。按[三臂上盖 (1)](triad.md#三份磁表)，$\mathcal J$ 的值和除以 $a(t)$ 的时间导数在这两份积分中均有共同上界，可逐项取极限。截断的导数为 $o(a)$，各有限项局部绝对连续。


每个固定项的极限就是在 $P$ 上用该项的普通磁矩。由[三臂的真实三点 (5)](tripod.md#在不动场上恰是三点数)逐点证明，
$$
             \mathcal J(t,y)\longrightarrow
                  (\epsilon L_0)^3\frac{c_P}{4\pi}|y|^{-3}.
$$
该证明亦适用于抹窗，因各臂末端的径向投影是同样的归一基。这个极限的两端边界项抵消，$\int_S |y|^{-3}\,d^3y=4\pi b$，故 $c_*\to c_P$。

现在 $c_P=0$。取任一时刻列，取子列令 $v(t)/a(t)\to\lambda$。由[散度序列与速度 (5)](history.md#局部连续速度)，每一普通矩的导数除以 $a(t)$，在固定时间偏移处都趋于 $\lambda\mathcal V_P(e)$ 在该矩上的值。模板各层按自身半径的二点单位求导。若 $\lambda=0$，共同上盖立即给 $c_*'/a\to0$。若 $\lambda\ne0$，逐项一阶变分在轨道导数除以 $v$ 后给单位方向，且这些级数在所需小圆盘上绝对一致收敛。又 $d'/v\to-c_P=0$。这恰是[三个极点系数](fourpoint.md#三个极点系数)所用的条件，因此
$$
               \frac{\partial_t\mathcal J(t,y)}{v(t)}
                    \longrightarrow(\epsilon L_0)^3 I(y),\qquad
        I(y)=\operatorname{Fp}\int
             \langle e(0)e(y)e(\infty)e(x)\rangle_P\,d^3x .
$$


说明与该证明的接口。[一次变分的乘积式 (3)](fourpoint.md#一次形式变分的乘积式)只需在每个固定三重幂系数上，消去各臂的分割后恢复原始三组磁矩及其变分。末端 $y$ 处的标量系数平移不变，因为零阶和一阶的连续极限均平移不变，在固定 $y$ 处使用中心为零的双端标量矩阵完全等效。抹窗上的三臂常数项证明逐项相同，各模板在同一开环内，局部交错时可先把点表取在严格径向有序的互离小窗中。选择等变模板时已经可以作此要求。以球面投影消掉低能时，对**整份模板向量**的投影为零，故[三臂常数项](subtraction.md#三个臂的常数项)只须使用其径向谱展开的共同余项。各固定接触减项在互离紧集上有同一可积上盖。由此使用引文不需要一条非静止整轨，也不需要预设端点能量。

按[四点数的缩放](subtraction.md#四点数)，$I(y)=|y|^{-3} I(e_1)$，因此 (5) 的两端边界项在变分后仍相消。式 (1) 的前系数求导部分除以 $v$ 后趋零，代入即得 (3)。时刻列任意，特别包含符号变化或任意小速度的情况。

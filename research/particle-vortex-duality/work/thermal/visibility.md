# 一个平面小块的预测足以保留磁质量原子

**条件推导，待复核。** 三维最近邻自由 XY，任意 $R\to\infty$，取 $0<\beta_R<\beta_\chi$。记 $m=m(\beta_R)$ 为轴向磁质量，$G$ 为当前温度的点积二点。仍用临界盒和 $X_R$、$v_R^2=X_R/R^3$ 和 $z_R\asymp1/v_R$。沿用[整层谱](../mass/inversion.md#整层谱的原子)
$$
       H_n=\sum_{z\in\mathbb Z^2}G(n,z),\qquad
       a(\beta_R)=\lim_{n\to\infty}e^{mn} H_n\ge1 .
$$
这里只要求 $0<c_0\le Rm\le C_0<\infty$。例如可以[直接用指数率调温](../mass/inversion.md)，也可用[周期小盒的热差判据](cell.md)。**不先假设** $\chi(\beta_R)\gtrsim X_R$、热磁二点在物理距离上有下界、热预测指数或共形性。

## 一个精度的输入

时间坐标记为首轴。将时间零整平面铺成边长 $\lfloor R\rfloor$ 的不交格点小块，取其中一片 $D$，记其中心的最近格点为 $o$。令 $B$ 是以 $o$ 为心、半径 $\lfloor bR\rfloor$ 的格盒，$b\ge2$ 固定。用 $\mathcal E_B$ 记盒外全部自旋。另固定 $d>b+2$。

**小块预测条件。** 给定下文确定的 $\eta_0>0$，有一个固定有限表 $\mathcal P$，每项为若干个光滑体积磁窗的奇多项式，测试支撑在中心半径 $d$ 的物理盒中，使用上述临界磁单位。要求对所有充分大的 $R$ 和 $D$ 上一切实反号奇函数 $\|F\|_2\le1$，可取 $P\in\mathcal P$ 使
$$
     \|\mathbb E_{\beta_R}[F\mid\mathcal E_B]-P(\Phi_R)\|_2
                                 \le\eta_0 .                        \tag{1}
$$
以 $o$ 为坐标原点。范数均取当前热态的普通概率范数。只需对第二节中出现的那一族 $F$ 使用。$\eta_0$ 只依赖 $d,c_0,C_0$，不依赖表的项数、次数或系数。

这是[强壳预测 K](../../../ising-to-o-n/work/ising-iii/shell.md#条件)在**实际变温列**上的一个小部分。若该列已有磁律且这一片的外预测在共同空间 $L^2$ 相对紧，每个极限可由半径 $d$ 内的局部极限磁场读取，则对任意固定精度有 (1)。的确固定磁多项式在共同空间可取强收敛，局部磁多项式因 Wick 指数矩而稠密，反号对称取奇部不增加误差。对可数稠密表若前 $j$ 项在某一越来越大的格距倒数上都不足，沿这批残差最坏的小块函数取外预测强收敛子列，与极限多项式逼近矛盾。单独的临界 K 及热磁场弱收敛均未直接给出 (1)。

**命题。** 在 (1) 下，存在一致的 $c>0$ 使
$$
      \boxed{\qquad
           a(\beta_R)\ge c R^2 v_R^2=c X_R/R,\qquad
           \chi(\beta_R)\ge c X_R .
      \qquad}                                                      \tag{2}
$$
沿 $R m\to\mu>0$ 的一条热磁收敛列，遂有[层谱检验](../mass/limit.md#一个二阶矩与一个层谱检验)中的 $\sigma(\{\mu\})>0$，可见磁质量恰为 $\mu$。原子是横向动量零处的层谱原子，未由此断言三维孤立单粒子壳。这里代替了[单端相对预测 (9)](cell.md#与可见谱底的区别)，只要求固定精度的绝对误差，不需要对每个远距取得与真实二点同阶的精度。

## 从整面命中到一批局部向量

先固定 $R,\beta_R$，取 $n>k=\lceil dR\rceil+2$。任取非负、有限支撑的切向权 $\omega_z$，满足 $\sum_z\omega_z^2=1$。两种位置的层读数写作
$$
    U=\sqrt2\sum_z\omega_z s^1_{(-n,z)},\qquad
    h_\omega(l)=\sum_{z,z'}\omega_z\omega_{z'}G(l,z-z').
$$
对平面小块 $D_i$，令 $P_i U=\mathbb E[U\mid s_{D_i}]$。则
$$
                 h_\omega(2n)\le\sum_i\|P_i U\|_2^2 .                \tag{3}
$$
事实上从 $(-n,z)$ 到 $(n,z')$ 的普通桥必有一片被命中。逐片用[空轴预测 (1)](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)，该命中质量至多为两端 $\sqrt2s^1$ 在该片上的预测内积。反射固定该片的每个点，正侧端预测等于反射后的负侧预测。按非负权相加给 (3)。该不等式可先在大对称自由盒用相同铺片，固定片的预测内积由给定有限集合后的局部配分比连续性过极限。也可直接取普通桥极限，见[开迹紧性](window.md#一条迹在远面和内盒的费用)。

若 $\|P_i U\|_2>0$，令 $F_i=P_i U/\|P_i U\|_2$，否则令 $F_i=0$。这是 (1) 真正需要的全部输入函数。把 (1) 平移至该片，写为
$$
             \mathbb E[F_i\mid\mathcal E_{B_i}]
                    =Q_i+E_i,\qquad Q_i\in\mathcal P_i,\quad
                         \|E_i\|_2\le\eta_0 .
$$
最近邻条件独立使左边只读 $B_i$ 的外一层。故 $Q_i,E_i$ 都支在半径 $k$ 的格盒内且反号奇。因为 $U$ 在该盒之外，
$$
            \|P_i U\|_2=\mathbb E[U Q_i]+\mathbb E[U E_i].          \tag{4}
$$

## 残差求和不支付小块数

在任一坐标方向，反号奇的两个有界支撑 $L^2$ 读数若有坐标间隙 $l$，其配对绝对值至多为各自二阶范数的乘积乘 $e^{-ml}$。这是[格点转移谱底 (2)](../mass/threshold.md#谱的下限)在两支撑间保留 $l$ 步转移所得，反射范数各不超过普通二阶范数。把小块编号看作 $\mathbb Z^2$，选两中心差最大的切向坐标，得
$$
          |\mathbb E[E_i E_j]|
                 \le C_d \eta_0^2 e^{-c |i-j|_\infty}.
$$
常数只需 $d,c_0,C_0$。Gram 阵的绝对行和一致有界，故对任意普通 $L^2$ 读数 $W$，
$$
               \sum_i|\mathbb E[W E_i]|^2
                                 \le C\eta_0^2\|W\|_2^2 .
$$
具体地先对有限线性组合 $\sum c_i E_i$ 用行和，再取对偶。取 $W=\mathbb E[U\mid s_{\{t=-k\}}]$。整层分隔及时间反射给
$$
     \mathbb E[U E_i]=\mathbb E[W E_i],\qquad
     \|W\|_2^2=h_\omega(2n-2k).
$$
这里用齐次自由态的[整层 Markov 性](../../../ising-to-o-n/work/ising-ii/plane.md#整层-markov-性)。因此 (4) 的残差平方和至多 $C\eta_0^2 h_\omega(2n-2k)$。

## 只剩有限组磁窗

对任一个 $Q_i$，展开[磁配对界](../../../ising-to-o-n/work/os/cluster.md#分量不等式)，$U$ 的一条腿必接到一枚窗。余下各对的涂抹均由当前二点增至临界得到常数上界。设 $D'_i$ 是支撑格盒在横向的投影，有
$$
  |\mathbb E[U Q_i]|
      \le \frac{C_{\mathcal P}}{v_R R^3}
               \sum_{|s|\le k}\sum_{w\in D'_i}
                     \sum_z \omega_z G(n+s,w-z).
$$
$D'_i$ 覆盖重数有界。用每盒至多 $C_d R^3$ 项的 Cauchy 及切向卷积的 $\ell^1$ 到 $\ell^2$ 估计，
$$
      \sum_i|\mathbb E[U Q_i]|^2
        \le \frac{C_{\mathcal P,d}}{v_R^2 R^3}
                       \sum_{|s|\le k} H_{n+s}^2
        \le \frac{C'_{\mathcal P,d}}{v_R^2 R^2}H_{n-k}^2 .           \tag{5}
$$
谱表示使 $H_l$ 在正半轴不增。现在将 (4) 平方，用 (3) 及两项估计，并把 $\omega$ 取为越来越大方片的 $\ell^2$ 归一化指标。因当前温度 $G$ 可和，$h_\omega(l)\to H_l$，故
$$
               H_{2n}\le C\eta_0^2 H_{2n-2k}
                          +\frac{C'_{\mathcal P,d}}{v_R^2R^2}H_{n-k}^2 .
                                                                    \tag{6}
$$
**此时仍固定格距。** 乘 $e^{2mn}$，送 $n\to\infty$ 得
$$
          a\le C\eta_0^2 e^{2mk}a+
                 C'_{\mathcal P,d}e^{2mk}a^2/(v_R^2R^2).
$$
取 $\eta_0$ 使第一项系数不超过 $1/2$，只须 $mR$ 的上界和前述行和常数。已有每个固定温度 $a\ge1$，故可除以 $a$，得 (2) 第一式。再用 $\chi\ge a\coth(m/2)$ 得第二式。按[连续层谱 (4)](../mass/limit.md#一个二阶矩与一个层谱检验)定义，$R m$ 处的质量即 $a\coth(m/2)/X_R$，沿收敛列有统一正下界。

若温度来自[周期小盒的质量结论](cell.md#只需比较一层上的两种外源)且已有[真实升温磁律](hot.md#同一原列的结论)，则 $\lim Rm(\beta_R(t))$ 的每个聚点都是同一磁律可见谱底。因而在适用 (1) 的原列上，质量本身收敛。参数沿收敛序列也满足同样输入时，正温差紧段局部一致收敛。

# 对内外联合测试的单侧时空平移

**研究推导，待复核。** 取[任意高于压强的分离尺度](slow.md)和[时间、动量的局部升能谱](tilt.md)。固定有界开矩形 $U\Subset O\Subset W$，记 $F$ 为支在 $U,W^c$ 及任意参考上的联合收缩列。令 $r=R/g$，$K_R=rH$，$P_R=rP_{\rm lat}$，$P_M^R=\mathbf1_{K_R\le M}$。在单次压缩 $b$ 中只将真自由平面的总能量限制到所有固定有限带的闭包 $\mathcal R$，参考能量为零。

## 结论

对固定 $t\in\mathbb R,y\in\mathbb R^2$，定义
$$
       \Gamma_R(t,y)(X\otimes Y)
           = e^{itr h_*(H)} \tau_{[ry]}(X)e^{-itr h_*(H)}Y ,
$$
$X$ 支在 $U$，$Y$ 支在 $W^c$，参考按线性放大。$[ry]$ 表最近格点，$h_*$ 是[联合位移的高端截止](moving.md#实时间收缩)。仅在各固定 $P_M^R$ 的两端压缩中按正规延拓读此式。在所有紧参数集上这些归一化读数等度连续至一致趋零的误差。记极限为 $\Phi_{t,y}(F)$，即两端有限带上的超积读数。

记 $L_v=L_v(O)$。对任意 $|v|<1$，
$$
         \boxed{\qquad
           \operatorname{Ad} e^{it L_v} b(F)=\Phi_{t,tv}(F).
                          \qquad}                                  \tag{1}
$$
因此[各方向的局部能量动量](cone.md)或[双侧选择](balance.md)中的任一组 $E,Q$ 都有
$$
        \boxed{\qquad
          \operatorname{Ad} e^{i(t E+y\cdot Q)} b(F)
                                      =\Phi_{t,y}(F).
                        \qquad}                                    \tag{2}
$$
没有要求 $F$ 能用固定项数的两侧乘积逼近。

## 先取整步位移

在 $y$ 取紧集时，只平移 $U$ 因子 $k=[ry]$ 格得到 $F^{(k)}$，仍是收缩，支撑在同一稍大内矩形及外部。由[真格点精确换标 (1)、(3)](../modular/move.md#结论)，
$$
        \|P_M^R(F^{(k)}-F^{(j)})P_M^R\|
            \le C(M+\mathcal P_R/g)\,|k-j|/r+o(1)                  \tag{3}
$$
对 $|k|,|j|\le C r$ 成立，任意参考照用。确实，左右两酉在外部恒等，把酉与伴随各移到一个低能末端即可。

[单侧时间位移](annular.md#结论)及[实轴拼合](moving.md#在实轴拼合)给
$$
         \Phi_{t,y}(F)=\operatorname{Ad} e^{it L_0}\,
                                            b(F^{([ry])}).
                                                                        \tag{4}
$$
这里用[可变窗版本](slow.md#升能子空间与联合位移)，对任意一列联合收缩取得时间参数的等度连续性。若 $t_R\to t,\ y_R\to y$，先把 $t_R$ 换成 $t$，再用 (3)，(4) 的极限不变。$L_0$ 保持有限带，因此只需 (3) 在任意稍大带上成立。紧性与反例子列即给所述时空参数的等度连续性。

## 在中间留一个能带

固定 $v$。取充分小 $h>0$，原格 $H\le h$ 上 $h_*(H)=H$，且 $|P_{\rm lat}|\le (1+\epsilon)H$，$(1+\epsilon)|v|<1$。令 $\eta(H)$ 为非负 Gevrey 截止，支在 $H<h$，零附近恒一。按[类时方向的高端选择](tilt.md#动量的高端与整步平移)令 $K_R(v)$ 在此带上为 $K_R+v\cdot P_R$，在整个空间与 $K_R$ 有双侧比较。把 $h$ 再取小即可满足动量截止在此带的恒一要求。

在两个 $P_M^R$ 端点之间考察
$$
      G_R(t)(X\otimes Y)=
              e^{itK_R(v)} X e^{-itK_R(v)}\eta(H)Y .
$$
中间有固定原格带，按[低带核界](../action/direct.md#相邻两级相减)可取正规联合延拓。对某个固定 $d>0$ 有
$$
  \begin{aligned}
      &\sup_{|t|\le dg}\|P_M^R G_R(t)(\cdot) P_M^R\|_{\rm cb}\le C_M,\\
      &\sup_{|t|\le T}
          \|P_M^R(G_R(t)-\Gamma_R(t,tv))(\cdot)P_M^R\|_{\rm cb}
                                  \longrightarrow0 \qquad(T<\infty).
  \end{aligned}                                                      \tag{5}
$$

事实上，$X$ 两端均处在上述固定原格带内，两个动量差 $p$ 无回绕。在空间乘子 $e^{irtv\cdot p}$ 上添一枚零附近恒一、支在主支内部的 Gevrey 窗 $\zeta$，在有关谱差上仍恒一。展开为整数平移的和，系数 $c_m(t)$ 满足
$$
          |c_m(t)|\le C e^{-c|m-rtv|^\nu},\qquad\sum_m c_m(t)=1 .
$$
在 $|t|\le dg$，只保留 $|m|\le d_1 R$，其中 $d_1$ 小于空间余量的一半，$d$ 取得更小。其余项用核界，代价 $e^{C R^\mu}$，其中 $\mu<\nu$，可以被 $e^{-c'R^\nu}$ 吸收。即使平移后两支撑相交也只在中间有 $\eta(H)$ 的式子中支付这项费用。

对保留的整步，由[中间绝对能量截止的撤除](../modular/spatial.md#一组整数样本)及[联合完全正逼近](../modular/jointflow.md)，
$$
    P_M^R G_R(t)(F)P_M^R
       =\sum_{|m|\le d_1R} c_m(t)\,
                    P_M^R\Gamma_R(t,0)(F^{(m)})P_M^R+o(1).
$$
这里撤去 $\eta(H)$ 时仅剩通常的时间位移，与整步 $m$ 是否等于该时间无关。即将 $1-\eta(H)$ 在低能端写成高端平坦能量的严格单侧转移窗，每个乘积在 $|rt|\le d R$ 用交换估计，联合误差只乘固定原格带的核坐标数。对当前次序取引文的伴随即可。右端按联合实轴收缩一致有界。在紧时间窗上可先只留 $|m-rtv|\le M_0$，由 (3)–(4) 全换成最近整数位移，最后令 $M_0\to\infty$，得 (5)。

## 单侧转移窗

对[可变窗](slow.md#能量转移窗) $f_R$ 及相应固定 Gevrey 窗 $f$，记
$$
          \Psi_f(F)=\int\check f(t)\Phi_{t,tv}(F)\,dt .
$$
在两端固定能带超积上，$\Psi_f(F)$ 正是 $X\otimes Y\mapsto X_{f_R}Y$ 相应压缩的极限，$X_{f_R}$ 用 $K_R(v)$ 的转移计算。

为证明此事，先以 $\check f_R(t)\chi_R(t/g)$ 积分 $G_R(t)$，其中 $\chi_R$ 采用[时间截断](slow.md#升能子空间与联合位移)，支在 $(-d,d)$，小段恒一。因 (5) 与等度连续性，得到的压缩极限恰是 $\Psi_f(F)$。撤去 $\chi_R$ 时，误差频率窗 $e_R(\omega)$ 及前两阶导数满足
$$
              |e_R^{(j)}(\omega)|\le C e^{-c g(1+|\omega|)^\nu}.
$$
对 $|\omega|\asymp N\ge1$ 的二进片，含一片低端，Fourier 一阶范数至多 $C e^{-c'g N^\nu}$。由于左端在 $P_M^R$，且 $K_R(v)$ 与 $K_R$ 双侧比较，右端中间能量满足 $K_R\le C_v(M+N)$。按[单侧时间窗 (2)](annular.md#从联合位移读出一侧的转移窗)的核展开，只须再乘
$$
           \exp\{C_{M,v}(\mathcal P_R+
                          \mathcal P_R^{1-\delta}(gN)^\delta)\}.
$$
总和趋零，因 $\delta<\nu$ 且 $\mathcal P_R=o(g)$。剩下整份 $f_R$ 后中间能量在固定 $K_R$ 带上，$\eta(H)$ 已恒一。由此得所述极限。

对 $[a,b]$ 内的 $f$，现有
$$
        \Psi_f(F)\mathcal F_{O,v}(c)\subset \mathcal F_{O,v}(c+a)
                                    \qquad(c\in\mathbb R).
$$
逐项使用[升能子空间的移动](annular.md#升能子空间的移动)。内侧是单一紧含矩形，按固定带用 $e^{o(\mathcal D)}$ 费用展开为 $X_{f_R}Y$，$\mathcal D=\min(g,R^\nu)$，$Y$ 上加在所见谱差恒一的 $K_R(v)$ 转移窗。两侧字母都可用[类时真实代表](tilt.md#升能表)换序，故把 $Y$ 移到原表输入即可，允许参考。输出再以 $K_R(v)$ 的窗取固定带，移到输入仅改变窗的相位，最后撤去该带。卷积扩宽量用原表的严格余量选择。对伴随同理，因 $\Phi_{t,tv}$ 保持伴随。故按[识别两份群](annular.md#识别两份群)的 Fourier 支撑论证得到 (1)。

## 三个方向

联立 (1)、(4)，在 $\mathcal R$ 上有
$$
          b(F^{([rtv])})=
                 \operatorname{Ad} e^{it(L_v-L_0)} b(F).
$$
取 $v=\pm e_i/2$，反复应用该式于移动后的 $F$，以 (3) 忽略有限次整步舍入差，得到
$$
            b(F^{([ry])})=
                  \operatorname{Ad} e^{iy\cdot R_*} b(F),
             \qquad R_{*,i}=L_{e_i/2}-L_{-e_i/2}.
$$

因此每个 $Z_v=L_v-L_0-v\cdot R_*$ 都与 $b(F)$ 强交换。由 (4) 即得 (2)。同一论证还说明，由 $K-E,P-Q$ 生成的外侧作用是在总时空平移中抵消上述内位移，因总生成元与内生成元强交换。

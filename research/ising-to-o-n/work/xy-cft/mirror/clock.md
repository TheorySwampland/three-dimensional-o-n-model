# 在整份内外代数上实现局部内旋转的短时间平均

**条件定理，研究推导待复核。** 取[任意平面权的面积与平方和估计](sheet.md)的临界自由 XY，假设标准柱曲率一致有界。记 $A$ 为原真整数面的一步正收缩，$H=-\log A$，$\mathsf H=R H$，$P_v=\mathbf1_{\mathsf H\le v}$，$D=h(H)$ 是[原格步的 Gevrey 截断](filter.md#结论)，$\alpha_t=\operatorname{Ad}(e^{itD})$。本页 $N_x$ 是角动量。支撑空间按 $x/R$ 计。

## 结论

固定两开方窗 $I\Subset O$，$I$ 有界。取实 $f\in C_c^\infty(O)$，在 $\overline I$ 的邻域为一。设
$$
      Q_R=\sum_{x} f(x/R) N_x,\qquad
      Q_I=\sum_{x/R\in I} N_x.
$$
取固定实光滑测试 $g$，支在充分短的时间区间 $(-\delta,\delta)$，积分为一。定义
$$
       K_R=P_{aR}\int g(t)\alpha_{Rt}(Q_R)\,dt\ P_{aR},
                         \qquad a>0\text{ 固定充分小}.
$$
这是有界自伴算子，在带外补零。则
$$
  \boxed{\qquad
          \|K_R\|\le C R,\qquad
          \|K_R(1+\mathsf H)^{-1}\|\le C,\qquad
          \|(1+\mathsf H)^k e^{isK_R}(1+\mathsf H)^{-k}\|
                                      \le e^{C_k |s|}.
           \qquad}                                                 \tag{1}
$$
$k$ 是任意固定非负整数。对 $I$ 与 $O^c$ 上任意**联合**量子收缩 $Y$，允许任意辅助，有
$$
 \boxed{\quad
      \|P_{R^\sigma}
        (e^{isK_R}Y e^{-isK_R}-e^{isQ_I}Y e^{-isQ_I})
                                                  P_{R^\sigma}\|
                                       \le C_p R^{-p}
            \quad (0<\sigma<1,\ p>0).\quad}                         \tag{2}
$$
$s$ 在任一固定有界区间内。常数 $a,\delta$ 不随精度变化。$K_R$ 不是严格支在 $O$ 的算子；下文另给[环带上的严格修正](dressing.md)。

## 改动导数在短实时间内交换

若单条边强度方向在小方窗内，其一步导数为 $B$，不微分首值，记 $L_A(B)$ 为 $h(-\log A)$ 的[单步格点导数](slope.md)。$Y$ 支在距它至少 $cR$ 处，可占全部补因子及任意辅助。对某个固定 $a_0>0$，
$$
  \sup_{|s|\le \delta R}
      \|P_{a_0 R}[\alpha_s(L_A(B)),Y]P_{a_0 R}\|
                        \le C e^{-c_1 R^\nu},                       \tag{3}
$$
$h$ 的 Gevrey 阶为 $1/\nu$。允许 $B$ 是一步插入任一固定有界角函数，特别是横键的**角流**。

说明两处改变。原图上按[相隔一步的两次序](kinetic-step.md#外带和几何)取三份本征值 $\lambda,\xi,\mu$，外侧谱在一附近。若 $F(x)=h(-\log x)$，$G=F^{[1]}$，$Y$ 在左的乘子用
$$
    \mu G(\mu x,\mu)e^{is(F(\mu x)-F(\mu))},\qquad x=\xi/\mu.
$$
$Y$ 在右的乘子用
$$
    \lambda G(\lambda,\lambda x)e^{is(F(\lambda)-F(\lambda x))},
                           \qquad x=\xi/\lambda.
$$
它们在 $x=1$ 的芽分别是 $-(\log x)/(x-1)$ 乘 $x^{-is}$ 和 $x^{is}$，满足[对数差商的换元](slope.md#对数差商的换元)。在全区间，按[非驻相拼接](passage.md#一枚多项式的额外变量)近似，保持指定阶 Taylor 系数，误差及必要外参数导数至多 $C e^{-c_1 R^\nu}$。时间参数只须小于多项式次数的固定小倍数。将几何消去与谱误差分开，按[固定能带的撤白](curvature.md#保持两端的消去)取得 (3)。两侧辅助在[开口段外份](../action/defect.md#只切开一个时间段)中去掉。

## 只在角速度变化处出现导数

$\tau_r=\operatorname{Ad}(e^{ir Q_R})$。由 $A=UVU/\lambda$ 和 $Q_R$ 与 $V$ 交换，有
$$
         \left.\partial_r\tau_r(A)\right|_0
                  =\sum_{e=xy}\pm(f(x/R)-f(y/R)) B_e,
$$
其中 $e$ 遍历时间零面横边，$B_e$ 为在一步两端各读一半相应角流的核，符号按边的约定。该式可直接由[整数切口的换元](../energy/band.md#整数插入的欧氏块)取得；有限集合的角速度下，指数半权差的算子范数可微。因 $F$ 光滑，
$$
                i[Q_R,D]=\sum_{e=xy}\pm(f(x/R)-f(y/R))L_A(B_e).
$$
这也是有界交换子，$e^{itD}$ 保持 $Q_R$ 的域。每个系数不为零的边距 $I\cup O^c$ 至少 $cR$。故 (3) 及 Duhamel 积分给
$$
   \|P_{a_0R}[\alpha_s(Q_R)-Q_R,Y]P_{a_0R}\|
                     \le C e^{-c_2R^\nu}
                             \qquad (|s|\le\delta R).               \tag{4}
$$
至多 $O(R^2)$ 条边和 $O(R)$ 积分长度可由指数误差吸收。即使 $Y$ 与 $Q_R$ 不保持共同域，差本身有界。$[Q_R,Y]=[Q_I,Y]$ 按低能端配对成立，因为其余角动量只在环带上。对固定原始能带有 $\|N_x P_{a_0R}\|\le C$，由[单点角尾](../action/edge.md#先估容易舍去的端块)即得，故 $Q_I,Q_R$ 用于这类配对的单侧范数至多 $C R^2$。

## 短平均的能量带

取 $0<a<a_0/4$，令 $E_j=\mathbf1_{[j,j+1)}(\mathsf H)P_{aR}$，$j\ge0$。由[平方和](sheet.md#结论)及 $\sum_x |f(x/R)|^2\le C R^2$，
$$
        \|E_i Q_R E_j\|\le C(1+\max(i,j)).
$$
平均后，对每个固定 $m$，
$$
    \|E_i K_R E_j\|\le C_m(1+\max(i,j))(1+|i-j|)^{-m}.              \tag{5}
$$
确实，两带内 $R D=\mathsf H$，将每带能量减去左端后，对 $e^{it(i-j)}$ 分部积分，余算子各次导数一致有界。行列求和给 (1) 前两式。令 $W=1+\mathsf H$。均有
$\|[W^k,K_R]W^{-k}\|\le C_k$，在 $(i,j)$ 块提取 $i-j$ 或带内有界差后，新增费用最多 $C_k(1+|i-j|)^{k+1}$，可由 (5) 求和。对平方范数微分得到 (1) 末式。

在 $P_{aR/2}$ 输入上，平均中的左端 $P_{aR}$ 可移去，误差为任意幂小。输出能量在 $aR$ 以上时 $RD$ 与输入有固定比例 $R$ 的间隔，将两侧的 $RD$ 以单位宽分带，至多 $O(R)$ 带，$Q_R P_{aR/2}$ 只付 $C R^2$。同一分部积分即可。因此对任意 $Y$ 如上，
$$
         \|P_{aR/2}([K_R,Y]-[Q_I,Y])P_{aR/2}\|
                                                \le C_p R^{-p}.     \tag{6}
$$
用 (4) 积分，并在有能量条件的一端先让平均角动量作用，另一端同理。这里没有给 $Y$ 的输出强加能量条件。

## 有限角度

固定 $s$，令 $Y(t)=e^{itQ_I}Y e^{-itQ_I}$，仍在同一表上。对
$$
                  e^{iu K_R}Y(s-u)e^{-iu K_R}
$$
在 $P_{R^\sigma}$ 的两个单位向量间微分。中间出现的恰是 (6) 乘 $i$。移动后的两端向量保持在 $P_{aR}$ 中。按 (1)，它们在 $1-P_{aR/2}$ 上的范数为 $O_k(R^{-k(1-\sigma)})$，可以支付该带上 $Q_I$ 的 $C R^2$ 费用。上述微分只要求端向量在 $Q_I$ 的域内，可先逐向量作，并用这一单侧界；$Y$ 任意有界。选 $k$ 后积分得到 (2)。

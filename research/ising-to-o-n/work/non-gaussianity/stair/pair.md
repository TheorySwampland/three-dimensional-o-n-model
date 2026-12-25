# 相邻两级台阶的任意联合读数之和

**研究推导，待复核。** 采用[标签与第二轴频率](joint.md#结论)的三维原态，任意固定有限整数 $N\ge3$。把[相邻两张切面](../reconnect/doublestep.md#结论)的切面法向改为第一轴。在同一对切面上所用的 $y$ 区间可和邻对大量重叠，长距离平移也可以沿切面法向。

## 结论

写 $U,V,Z$ 为 $x,y,z$ 三轴平移，频率分别为 $\xi,\eta,t$，由 $(-\pi,\pi]$ 代表。取 $0<|s|\le1$，$D<\infty$。对有限多个整数 $j$，每份 $F_j$ 是以下位置上全部自旋的任意二阶函数，
$$
            x=0,1,\qquad  |j-s y|\le D,\qquad z\in\mathbb Z .
$$
记 $f=\sum_j U^j F_j$，$\rho_f$ 为三轴联合平移谱。若整数 $n,k,m$ 满足
$$
            |n-s k|\ge b(|n|+|k|+|m|)>0 ,
$$
则对 $0<\delta<1/4$，
$$
 \boxed{\qquad
       \rho_f\{|1+e^{\mathrm i(n\xi+k\eta+mt)}|<\delta\}
                            \le C_{b,D}\delta\|f\|^2 .
       \qquad}                                                      \tag{1}
$$
常数与 $s$ 无关，取闭线性张成仍成立。对 $|s|\le1/16$ 的[斜面](../positive/oscillation.md#一个静态条件)，可将相邻两级台阶的所有位置作为一份，取 $D=2$ 即可。特别可任意联合读取三根相邻格柱，再对读数相加，三个检验方向均有统一反号间隙。$s=0$ 时斜面整体已是坐标面，可直接用[带上的估计](residual.md#任意第二轴带上的频带估计)。

## 两层分解和真实频率

先减去常数。应用[两端与余项](../reconnect/doublestep.md#两端与余项)时交换两轴，取 $L=1$。记 $X_j$ 为 $x=j$ 整层，$T$ 为 $L^2_0(X_0)$ 上的正转移，$D_x=(I-T^2)^{1/2}$。有
$$
          F_j=K_j+u_j+U v_j,\qquad
          B_j=D_x(u_j+v_{j-1}).
$$
其中 $K_j$ 与两端各自正交，加性部分按闭包理解，$D_x u_j,D_x v_j$ 由该页的等距公式给出。以 $\Theta:x\mapsto1-x$ 的奇偶性分成 $K_{j,\sigma}$，$\sigma=\pm1$。用
$$
           B(p)=\sum_j e^{\mathrm i jp} B_j,\qquad
           K_\sigma(p)=\sum_j e^{\mathrm i jp} K_{j,\sigma}.
$$
以下 $P$ 表 $V,Z$ 的任意公共谱投影，包括恒等。记
$$
 \begin{aligned}
       A_P(u,p)&=\|(I-e^{\mathrm i u}T)^{-1}P B(p)\|^2 ,\\
       w_P(p)&= A_P(p,p)+
                              \sum_{\sigma=\pm1}\|P K_\sigma(p)\|^2 .
 \end{aligned}                                                      \tag{2}
$$
则 $w_P(p)$ 是 $P f$ 的第一轴谱密度，取归一化 Haar 测度。确实加性部分由 Poisson 核给出。$K_j$ 的所有互异整数步平移分别正交，亦与所有单层项正交，所以在给定的频率 $p$ 上只须取 $K_j$ 的带相位和，再按反射奇偶分开。这里的相位和仍保留各 $j$ 的交叉项。该论证等价于在[两端公式 (3)](../reconnect/doublestep.md#两端与余项)中另读全部第一轴平移系数。

## 一次折回和辅助频率

令 $\vartheta:x\mapsto2-x$，
$$
       G_j=(I-\vartheta)(F_j+\Theta F_{j-1}),\qquad
       G(p)=\sum_j e^{\mathrm i jp}G_j .
$$
$G_j$ 只用了 $|j-s y|\le D+1$ 中的 $y$ 层。因此对它可用[标签的斜线估计 (1)](joint.md#结论)。由[一次折回 (4)–(5)](../reconnect/doublestep.md#一次折回两种频率)，$P G(p)$ 的第一轴真实频率 $u$ 上的密度为
$$
       W_P(u,p)=4\sin^2 u\, A_P(u,p)
        +\sum_{\sigma=\pm1}
           |1-\sigma e^{\mathrm i u}|^2
           |1+\sigma e^{\mathrm i p}|^2 \|P K_\sigma(p)\|^2 .        \tag{3}
$$
确实折回消去了 $x=1$ 的未知单层项，余下的两层差给出 $4\sin^2u$。对 $K_j+\Theta K_{j-1}$ 取带相位和后，在 $\sigma$ 分量出现因子 $1+\sigma e^{\mathrm i p}$。记
$$
       J_r=[r/4,r/2],\qquad
       M_{P,r}(p)=
              r^{-3}\|\mathbf1_{J_r}(U)P G(p)\|^2 ,
                  \qquad 0<r\le1 .
$$
$\mathbf1_{J_r}(U)$ 指第一轴频率落在该区间。对 $|p|\le4r$，由 (3) 有
$$
    M_{P,r}(p)\asymp A_P(r,p)
         +|1+e^{\mathrm i p}|^2\|P K_+(p)\|^2
         +r^{-2}|1-e^{\mathrm i p}|^2\|P K_-(p)\|^2
       \lesssim w_P(p).
                                                                    \tag{4}
$$

这里用 $|1-\lambda e^{\mathrm i u}|\asymp1-\lambda+|u|$，$0\le\lambda\le1$。若 $P$ 只读
$$
                    |p|\vee|\eta|\vee |t|\ge r ,
$$
则 $A_P(r,p)\asymp A_P(p,p)$。在 $|p|<r$ 时，这是因为[谱锥](../../ward/flux/cone.md#联合谱的下界)给出 $1-\lambda\gtrsim r$。由此在这些横频率上有
$$
     w_P(p)\ \lesssim\ M_{P,r}(p)+
          \|P K_+(p)\|^2+
          \|\mathbf1_{\{|\eta|\vee|t|\ge r\}} P K_-(p)\|^2 .
                                                                    \tag{5}
$$
即使 $p$ 取在 $\pi$ 或零点的邻域也有这个界。右侧最后两项正是为了处理 (4) 中可能很小的两个因子。

## 用局部平均读取两个余项

记 $E_p=\{|1+e^{\mathrm i(n p+k\eta+m t)}|<\delta\}$。在 $r|n-s k|\ge c_0>0$ 下，使用[斜线估计](joint.md#结论)于 $\mathbf1_{J_r}(U)G_j$，其中 $|\xi|\ge r/4$，得
$$
     \int_{|p|\le4r} M_{P_{E_p},r}(p)\,dp
           \le C\delta\int_{r}^{2r}M_{I,r}(p)\,dp
           \le C'\delta\int_r^{2r} w_I(p)\,dp .                     \tag{6}
$$
常数依赖 $D,c_0$。这里 $E_p$ 沿 $p$ 移动，辅助频率 $\xi=u$ 只用于给出横向间隙，不能把 $p$ 换成 $u$。

下面证明
$$
   \int_{|p|\le4r}\left(
        \|P_{E_p}K_+(p)\|^2+
        \|\mathbf1_{\{|\eta|\vee |t|\ge r\}}P_{E_p}K_-(p)\|^2
                     \right)dp
            \le C\delta\int_r^{2r} w_I(p)\,dp .                     \tag{7}
$$
虽然 $K_{j,\sigma}$ 可能不保留 $F_j$ 的第二轴支撑，[带符号的第一轴平均 (2)](residual.md#用整条第一轴取出余项)保留这一支撑。具体地，令
$$
   A_{h,\sigma}=h^{-1/2}\sum_{a=0}^{h-1}(-\sigma U)^a,\qquad
   F_{j,\sigma}=(I+\sigma\Theta)F_j/2 .
$$
对任一 $p$ 和横向投影 $P$，
$$
        \lim_{h\to\infty}
             \Big\|P\sum_j e^{\mathrm i jp} A_{h,\sigma}F_{j,\sigma}
                  \Big\|^2=\|P K_\sigma(p)\|^2 .
$$
这是先将 $F_j$ 作带相位的有限和再用上述恒等式。取 $\sigma=+$ 时可以先把 $A_{h,+}F_{j,+}$ 投到 $|\xi|\ge\pi/2$，余下乘子一致为 $O(h^{-1/2})$。因此正号项可应用有辅助间隙的[斜线估计](joint.md#结论)，负号项则凭所限的实际横频率直接应用同一估计。两边取 $h\to\infty$ 即得 (7)。交换积分时，对每个固定有限表可用 $\sum_j\|F_j\|$ 的常数倍控制各个向量范数，由带符号平均在相应奇偶空间上的收缩性即可。

## 回到实际平移

对 $r=2^{-l}$，$l\ge0$，取
$$
          r\le |p|\vee|\eta|\vee|t|\le4r .
$$
若这一区间与 $E_p$ 有交，则 $(|n|+|k|+|m|)4r\ge1$，故 $r|n-s k|\ge b/4$。在 (5) 中取 $P$ 为两项限制的横向投影，使用 (6)、(7)。依赖 $p$ 的投影可先对矩形频域使用 (2)、(3)，再按可测集合的单调类推广。得到该层在 (1) 左侧的贡献至多为
$$
                      C_{b,D}\delta\int_{r}^{2r} w_I(p)\,dp .
$$
全部 $[r,2r]$ 仅在端点重叠，且各实际频率中满足反号限制的部分都被覆盖，故求和即得 (1)。常数部分无贡献，取二阶闭包用投影连续性。

证明中没有要求单独控制 $K_{j,-}$ 在 $(\eta,t)$ 原点附近的相对质量，而是把该项连同邻接的两张切面在对应的第一轴辅助频率上一起读取。对连续三张以上第一坐标切面的联合作用，目前还没有 (3) 形式的消去。

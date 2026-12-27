# 整圈短管中单份活动原子的换侧

**研究推导，待复核。** 固定三维最近邻自由 XY 在 $\beta_\chi$ 的一份伸缩不动磁聚点及其[真实平面网](../fixed/inversion.md)。使用[短管后方的反演](../selection/round.md#仅在后方取一枚极点)、[完整模生成元的强导数](strong.md)及[交叉读数 (1)–(2)](../selection/score.md#一份交叉读数)。以下取内积第二槽线性。把某份微观原子上的读数放入整圈的交叉测试时，无须对该份算子假设能量上界。

## 一张移动的小盘

设 $r>0,\ d>r$ 固定，$c(\alpha)=d(\cos\alpha,\sin\alpha)$，$e(\alpha)=c'(\alpha)/d$。以 $D_\alpha$ 表以 $c(\alpha)$ 为心、半径 $r$ 的开盘，$T_{\alpha,h}$ 表它沿圆周向前扫过角长 $h$ 所得的开并。用 $K_E=-\log\Delta_{\mathcal R(E),\Omega}$。对每个 $\alpha$，以下变换在以盘心为原点的平面实施，最后搬回实际坐标。选后极点 $p=-re(\alpha)$，令 $U_\alpha$ 为[圆盘到半面](../selection/round.md#结论)的酉，含移心。定义
$$
          B_\alpha=\frac{\pi d}{r}
                 U_\alpha^* L_{(1-x^2)_+} U_\alpha ,\qquad
                          L_f=P_f^v+P_f^q .
$$
若 $\xi$ 是半径严格小于 $r$ 的一只平移双锥内、关于时间平移光滑的有界算子作用于真空所得向量，或固定有限个此类向量之和，则
$$
       \boxed{\quad
       (K_{T_{\alpha,h}}-K_{D_\alpha})\xi
                        =h B_\alpha\xi+O_\xi(h^{5/4})
              \quad\text{在向量范数中。}\quad}                    \tag{1}
$$
对 $\alpha$ 一致。$B_\alpha\xi$ 和 $K_{D_\alpha}\xi$ 连续随 $\alpha$ 变化。

说明 (1) 所用的图正则。用上文的反演坐标 $(x,z)$，初盘像为 $\{z<0\}$。后极点的一个固定邻域保持不动，指新增部分在该邻域为空，因为轨道起始方向和后方小角段法向的内积有固定负上界。新增部分的像只在一份固定紧盒内，$|z|\le C h$。对 $0\le s\le h$，移动盘沿 $z=0$ 在这份盒中为光滑族的图 $z=g_s(x)$，$g_0=0$。确实将反演逆式代入圆方程，零点纵导数在固定有界的横向范围内离零，故可用隐函数公式。由[后极点的速度](../selection/round.md#仅在后方取一枚极点)，
$$
                    \partial_s g_s(x)|_{s=0}=\frac d{2r}(1-x^2).
$$
所以整个开管的像是 $z<h f_h(x)$，$f_h=h^{-1}\max_{0\le s\le h}g_s$，远处置零。它们有共同 Lipschitz 界，且一致相差 $O(h)$ 于 $d(1-x^2)_+/(2r)$。取上确界不会放大共同的 Lipschitz 常数。

按[两根平行楔](../selection/round.md#反演后还能控制二次能量)，$N_2(U_\alpha\xi)=\|(1+H)^2 U_\alpha\xi\|$ 一致有界。二十四次模矩在实际圆盘和短管上用[两张实开片 (3)](../armmotion/heat.md#直到实轴)，因为整只小双锥可移入盘的内部或移至整段管的类空外部，平移窗口在小 $h$ 下一致。按酉搬动后同样成立。故[强导数 (1)](strong.md#结论)可用，以剖面的 $O(h)$ 误差替换光面生成元只损失 $O(h^2)$ 的向量范数。平移、旋转和固定反演给 $U_\alpha$ 的强连续选择。$N_2$ 有界及强连续给出 $H$ 图范数连续，故 $B_\alpha\xi$ 连续。盘模算子随刚性平移共轭，模矩尾一致有界，故 $K_{D_\alpha}\xi$ 也连续。

## 圈上同一原子的两个可能位置

令 $h=2\pi/M$，$M$ 整数趋于无穷，$\alpha_j=jh$。把平面按两只同心圆 $|y|=d-r,\ d+r$ 及所有 $T_{\alpha_j,h},T_{\alpha_j,2h}$ 的内外归属分成开原子，去掉边界。这里的原子只指相同归属的几何区域，允许不连通。取任一落在 $d-r<|y|<d+r$ 的非空原子 $O_h$。有两项结论。

* 对所有 $j$，$O_h$ 从 $T_{\alpha_j,h}$ 的外部变到 $T_{\alpha_j,2h}$ 内部的情形至多发生一次。
* 对任意收缩 $X_h\in\mathcal R(O_h)$，
$$
            X_h-\omega(X_h)1\ \longrightarrow\ 0
                                \quad\text{弱算子意义下}.            \tag{2}
$$
  对所选原子与收缩一致，亦可在紧向量族上读矩阵元。

事实上对 $y=\rho n_\varphi$，在一圈上所有使 $y\in D_\alpha$ 的 $\alpha$ 构成一段开弧，中心 $\varphi$、半宽
$$
             a(\rho)=\arccos
                    \frac{\rho^2+d^2-r^2}{2d\rho}
                       \ \in(0,\arcsin(r/d)] .
$$
长 $h$ 的扫过读数为一恰好是这段开弧碰到第 $j$ 个角格，因此对应一段非空且非全圈的连续格号。长 $2h$ 读数是当前和下一格的并，故只有起始格的前一格可能换侧。这个判断在整个原子上相同。

该段格号同时将 $\varphi$ 和 $a(\rho)$ 确定到 $O(h)$。沿任一原子列可再取子列使这两个角趋于固定值。径向式在闭环上连续，指定角宽后半径至多两解，若有两解则乘积为 $d^2-r^2$。故全部 $O_h$ 最终落在至多两点的任意小邻域中。任一算子弱极限与避开这两点的平面小盒代数对易。由[去直线与整面不可约性](../cofinal/exact.md#切开任意有限条直线)，它必为标量。扣真空均值即得 (2)。反例抽列及有界性也给出所说一致性。无需反解半径的 Lipschitz 界，两个根合并时仍可用。

## 换侧处保留哪一个槽

取一段闭角区间 $I$，及两枚固定有界自伴算子 $Y,Z$。分别支在对全部 $\alpha\in I$ 留有正余量的 $D_\alpha$ 外、内，在半径小于 $r$ 的平移双锥中且对实时间平移光滑。允许任一枚是恒等。$X_h$ 为上段的自伴收缩，要求它与这两枚算子对易，例如三者支撑两两正离。对 $V_h=Y Z X_h$，记
$$
        b_E(V_h)=i\langle V_{\rm 外}\Omega,K_E V_{\rm 内}\Omega\rangle
$$
为[完整模的交叉读数](../selection/score.md#一份交叉读数)。每次按实际 $E$ 选 $X_h$ 的内外，另一槽是固定光滑向量，故可把 $K_E$ 放在那一槽。对任意连续权 $\psi$，
$$
 \boxed{\begin{aligned}
     &\sum_{\alpha_j\in I}\psi(\alpha_j)
       [b_{T_{\alpha_j,2h}}(V_h)-b_{T_{\alpha_j,h}}(V_h)]\\
          &\hspace{2em}
              =i\,\omega(X_h)\int_I\psi(\alpha)
                    \langle Y\Omega,B_\alpha Z\Omega\rangle\,d\alpha
                      +o(1).
 \end{aligned}}                                                      \tag{3}
$$
端点各只取一次。无微观因子时直接取 $X_h=1$。对有限段之并及分段连续有界权同样成立。也可在每个 $j$ 更换两个固定因子，只要他们及其伴随在相应紧角段上强连续，支撑余量、上述能量和高矩上界一致；此时积分也用相应变化的两因子。

先对不换侧的 $j$ 作差。若 $X_h$ 在外，差为
$$
            ih\langle X_hY\Omega,B_{\alpha_j}Z\Omega\rangle
                      +O(h^{5/4}).
$$
若它在内，则为
$$
            ih\langle B_{\alpha_j}Y\Omega,X_h Z\Omega\rangle
                      +O(h^{5/4}).
$$
由紧向量族上的 (2)，两式逐项均为
$ih\omega(X_h)\langle Y\Omega,B_{\alpha_j} Z\Omega\rangle+o(h)$，误差一致。换侧处不能直接作这样的差。此时真实项为
$$
   i\langle K_{T_{\alpha_j,2h}}Y\Omega,X_h Z\Omega\rangle
       -i\langle X_hY\Omega,K_{T_{\alpha_j,h}}Z\Omega\rangle .
$$
用 (1) 将两份模生成元分别换成同一只初盘，只付 $O(h)$。再用 (2) 将 $X_h$ 换成 $\omega(X_h)$，两份初盘项由自伴性精确相消，误差为 $o(1)$。这种项只有一枚。最后其余项按 Riemann 和求极限，即得 (3)。若变化的两份算子取自固定紧族，以上证明只用对应的紧集和统一上界。

(3) 没有给出两槽同时含有任意随 $h$ 变化的高能向量时的上界。也没有把固定正直径的支撑穿过盘边时当成上述几何原子。本页适用的换侧假设是**同一枚**原子在整圈共同分槽中已有确定归属。

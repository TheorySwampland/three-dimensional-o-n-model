# 用双侧真空向量辨认标量迹的同区从属

**研究推导待复核。** 在任一磁聚点的原磁网 $M$ 上工作，$H$ 是实时间平移生成元。采用[实时间原函数](trace.md)的 $\Theta,\mathcal D_\infty$，以[整面芽](../fixed/sheet.md#整面与局部记录)和[穿过对易代数的复时间矩形](../comparison/germ.md)实现同区从属。只要求在真空端逼近，允许局部代表的范数随半径缩小按固定幂增长。此处不以双锥对偶为前提。

## 所需的局部代表

令 $\mathcal M(B)$ 是欧氏开集 $B$ 上的真磁记录。设 $s\downarrow0$ 沿某列，存在实读数
$$
        W_s\in L^p\big(\mathcal M(B(0,s/8))\big),\qquad
                   \|W_s\|_p\le C s^{-b},
                         \qquad p>2,\quad b<\infty .
$$
只要求在时间 $2s$ 之后、或在 $-2s$ 之前的任意磁柱词上，该读数与欧氏 $\Theta^E(0)$ 给出同一配对。可以在时间反射下取偶部。等价地，写 $\mathcal G$ 为零面芽，
$$
      \langle u,L_s(W)v\rangle
                   =E[\overline{\tau_{-2s}u}\,W\,(\tau_{2s}v)],
                       \qquad u,v\in L^2(\mathcal G),
$$
$\tau$ 是欧氏时间平移。若 $W$ 仅平方可积，以下只用 $u,v$ 中有一端为真空的式子。输入即
$$
        L_s(W_s)\Omega=L_s(W_s)^*\Omega=e^{-2sH}\Theta(0)\Omega .
                                                                    \tag{1}
$$
确实用两侧任意正时间磁柱词、[面芽的 Markov 读法](../comparison/germ.md#等时线性窗与板的读法)和反射空间稠密性即得。右端按有正热隙的向量读取。(1) 两端各有 $o(1)$ 的 Hilbert 范数误差也足够。

上述输入已由[球面上的标量代表 (1)](../pairsector/primitive.md#结论)给出。取半径 $s/16$ 的球面芽，$p=4,\ b=3$ 即可。该球面严格落在 $B(0,s/8)$ 中。于是每个所述磁聚点、任一时空开集 $O$ 都有
$$
           \boxed{\qquad
                \overline{\Theta(f)|_{\mathcal D_\infty}}
                       \text{ 从属于 }M(O)
                              \qquad(f\in C_c^\infty(O)).
                  \qquad}                                          \tag{2}
$$
由[无迹部分的同区从属](../pairsector/shear.md#结论)及下文的共同域论证，$T_{ij}=T^0_{ij}-\eta_{ij}\Theta$ 亦然。这里的闭包不要求自伴。

## 在原来的一份场上只保留有限报告

取网距 $h=s^2$，在 $B(0,3s/4)$ 内读[光滑单网](rigid.md#结论)，窗支撑在 $B(0,s)$。实报告坐标数 $n\le C s^{-3}$。写 $Y=S+N$，$S_i=\Phi(f_i)$，$E|S|^2\le Cn$，$N$ 为独立标准高斯。由该页 (1) 和条件 Pinsker，固定一份确定计划使内 $s/8$ 球同外 $s$ 球以外全部真磁记录 $\mathcal B$ 在给定 $Y$ 后的平均总变差至多 $C e^{-c/s}$。固定计划可按平均选取。设
$$
                    g_s(Y)=E[W_s\mid Y].
$$
则
$$
        \left\|E[W_s\mid Y,\mathcal B]-g_s(Y)\right\|_2
                                     \le C e^{-c'/s}.
$$
确实在 $W_s$ 上取充分慢的指数截断，条件总变差给预测差的一阶界。尾用 $p$ 阶矩，再与 $p$ 阶插值得二阶结论。因两张时间面芽均在 $\mathcal B$ 中，先对给定场的报告噪声取期望，$E_N g_s(S+N)$ 代替 $W_s$ 只改变 (1) 两边向量至多此误差。

将 $g_s$ 截在 $|g_s|\le s^{-A}$ 和 $|Y|\le s^{-B}$，其中 $A>bp/(p-2)$，$B>A+2$。前一损失的二阶平方至多 $C s^{A(p-2)-bp}$，后一项由二阶报告矩至多 $C s^{2B-2A-3}$。沿用 $g_s$ 表截断函数。将高斯卷积写成
$$
        \widehat W_s=(g_s*\gamma_n)(S)
                   =\int e^{i\lambda\cdot S}\,d\mu_s(\lambda),
         \qquad
       d\mu_s=(2\pi)^{-n}\widehat g_s(\lambda)
                                  e^{-|\lambda|^2/2}\,d\lambda .
$$
由体积上盖，$\log(2+\|\mu_s\|_{\rm TV})\le C s^{-C_1}$。把信号按共同欧氏时间网作 Riemann 和，空间仍用光滑窗。固定 $s$ 后，按[等时线性窗](../comparison/germ.md#等时线性窗与板的读法)的二阶连续性和卷积函数连续有界性，可选到额外二阶误差至多 $s$。仍记该读数为 $\widehat W_s$。每个频率上的指数项是若干个等时磁酉的乘积，时间在 $[-s,s]$，空间支撑在 $s$ 盘。于是对有界板 $C_s=L_s(\widehat W_s)$ 有
$$
  \boxed{\quad
    C_s\Omega=e^{-2sH}\Theta(0)\Omega+o_{\mathcal H}(1),
       \qquad C_s^*\Omega=e^{-2sH}\Theta(0)\Omega+o_{\mathcal H}(1).
        \quad}                                                      \tag{3}
$$
特别两端的范数至多 $C s^{-3}$，只用[三次热隙上界](trace.md#输入和结论)。这里没有要求在所有高能输入上有 (3) 的逼近。

## 以近全纯测试穿过矩形

取 $V\in M(O)'$，$\|V\|\le1$。先证对实测试 $f$，
$$
              \langle\Theta(f)\Omega,V\Omega\rangle
                            =\langle\Omega,V\Theta(f)\Omega\rangle .
                                                                    \tag{4}
$$
内积第二槽线性。可将测试分到一只实时间区间 $J$ 与空间片 $P$ 的乘积上，$\overline J\times\overline P$ 在 $O$ 内。取较大的区间 $J'$ 留固定正余量，$J'\times P$ 仍在 $O$ 内有余量。记 $U(t,y)$ 为平移酉，
$$
                       V_{t,y}=U(t,y)^* V U(t,y).
$$

固定 $y\in P$。如[相邻时刻的换序](../comparison/germ.md#在相邻时刻穿过对易代数的一枚算子)，在
$|\Re z|\le2s,\ \Im z\in\overline{J'}$ 有全纯函数 $G_{s,y}(z)$，连续至边界且
$$
 \begin{aligned}
    |G_{s,y}(z)|&\le\|\mu_s\|_{\rm TV},\\
    G_{s,y}(-2s+it)&=\langle\Omega,V_{t,y} C_s\Omega\rangle,\\
    G_{s,y}( 2s+it)&=\langle\Omega,C_s V_{t,y}\Omega\rangle .
 \end{aligned}                                                       \tag{5}
$$
具体地，在每个频率的有序热乘积内，把 $\Re z$ 所在两相邻欧氏时刻之间的热步替换为
$e^{-(z-t_j)H}V_{0,y} e^{-(t_{j+1}-z)H}$，含两端的时刻 $\pm 2s$。共同边上所需交换仅为 $V_{t,y}$ 同支在 $s$ 盘的等时磁酉交换，因而各段拼合。由 (3)，两条长边上有 $C s^{-3}$ 的界。在 $\Im z\in J$ 的子矩形，短边调和测度至多 $C e^{-c/s}$。对 $\log|G_{s,y}|$ 用两常数定理，频率代价只以 $\log(2+\|\mu_s\|_{\rm TV})$ 出现，得整个子矩形上
$$
                             |G_{s,y}|\le C' s^{-3}.                 \tag{6}
$$

为克服最后的幂，取整数 $N\ge4$，写 $z=\sigma+it$，在矩形内置
$$
         p_y(z)=\sum_{j=0}^N
                    \frac{(-i\sigma)^j}{j!}\partial_t^j f(t,y).
$$
$|\partial_{\bar z} p_y|\le C_f s^N$，且在短边附近恒零。在 $G_{s,y}p_y$ 上用复平面 Stokes 公式再对 $y$ 积分，长边两项之差为 $O_f(s^{N+1-3})$。可先将两条长边稍向内移，再用连续性。这里不能只取不含 $\sigma$ 的测试直接估计面积项。

每一长边上，把 $p_y$ 换回 $f$ 的费用为 $O_f(s)$。确实对每个 $j\ge1$，去掉 $s^j$ 因子后，(5) 含 $\partial_t^j f$ 的积分均一致有界。例如第一条长边使用
$$
   \begin{aligned}
       \int\partial_t^j f(t,y)\,U(t,y) C_s\Omega\,dt\,d^2y
           &= e^{-2sH}\Theta(\partial_t^j f)\Omega
                                                +o_{\mathcal H}(1).
   \end{aligned}
$$
这是 (3)、真空不变性及[涂抹的能量块](trace.md#实时间场及类空交换)的直接结果。第二边改用 $C_s^*\Omega$。因此 Stokes 比较在两长边都可只保留 $f$。同一式取 $j=0$ 再送 $s\downarrow0$，恰给 (4)。

## 从真空换序到闭图

取 $\operatorname{supp}f\Subset O_1\Subset O$，$O_1$ 有界。将 $V$ 作充分短的实时间光滑平均得 $V_\delta\in M(O_1)'$。该平均及伴随均保持 $\mathcal D_\infty$ 并在图拓扑连续，因各阶时间交换子有界。

选一只远处小双锥 $D$，同 $\overline{O_1}$ 严格类空。可使在[平均射线 (4)](trace.md#平均一族射线)中选择一份 $\chi$ 后，对全部 $r\ge0,\ u\in\operatorname{supp}\chi$，$O_1-r u$ 同 $D$ 仍严格类空。确实将 $D$ 放在某个空间方向的远点，取 $\chi$ 支在该方向的小邻域。对 $A,B\in M(D)$ 取保持 $\mathcal D_\infty$ 的短时光滑制备，初始区域取较小双锥，支撑留正余量。则
$$
            \Theta(f)A\Omega=A\Theta(f)\Omega,\qquad
            \Theta(f)B\Omega=B\Theta(f)\Omega .
$$
先对任一有限射线截断使用[无迹张量的同区从属](../pairsector/shear.md#结论)，涂抹支撑与 $D$ 有余量，故同 $A,B$ 交换。再以[共同图域收敛](trace.md#实时间场及类空交换)去掉射线截断。这一步没有先用 (2)。

将 $A^* V_\delta B\in M(O_1)'$ 代入 (4)。对实 $f$，场在共同域上对称，因此
$$
       \langle A\Omega,\Theta(f)V_\delta B\Omega\rangle
           =\langle\Theta(f)A\Omega,V_\delta B\Omega\rangle
           =\langle A\Omega,V_\delta\Theta(f)B\Omega\rangle .
$$
光滑制备的真空向量在 $\mathcal D_\infty$ 的图拓扑稠密。先以更小双锥的真空循环性作原 Hilbert 范数逼近，再以固定光滑核平均时间，最后送平均宽度趋零，见[局部图核心](../pairsector/witness.md#只看一次向量已经足够)。由此在整个共同域得到交换，复 $f$ 可按实虚部分别取和。

最后 $V_\delta\to V$ 强收敛，对任意 $\xi\in\mathcal D_\infty$，
$$
             (V_\delta\xi,\Theta(f)V_\delta\xi)
                         \longrightarrow (V\xi,V\Theta(f)\xi).
$$
由图闭性及共同域为所取闭包的核心，$V\oplus V$ 保持闭包的图。对 $V^*$ 同理，即得 (2)。对 $T^0$ 与 $\Theta$ 的有限和使用同一批 $V_\delta$，再取该和自己的闭包即可。此论证只使用了原磁网及其对易代数，没有改成所有包含楔的交。

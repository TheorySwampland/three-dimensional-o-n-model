# 一轴振幅配上任意弱白表恢复磁场

**条件原格定理，研究推导待复核。** 三维零场最近邻铁磁 XY 在 $\beta_\chi$ 的全格自由态，只假设[非零全格距磁极限 W](../normalization.md)。本页不需柱曲率、单盒恢复、正场检验或共形。给出单轴的**绝对值**后，任意小固定剂量的双色白表即可恢复两色磁窗。只读一色白表时，若轴向合适，一样能恢复两色。

## 记号与结论

写 $z_i=s_i^1+\mathrm i s_i^2=e^{\mathrm i\theta_i}$。取[真二荷](../pole/harmonic.md#结论)的单位
$$
  G(v)=E z_0\bar z_v,\qquad g_N=G(Ne_1),\qquad
  b_N^2=E z_0^2\bar z_{Ne_1}^2,\qquad d_N=b_N/g_N .
$$
记 $q=2\Delta$、$D=D_2$，由[严格维数](../endpoint/coincidence.md)和 W，有 $1<q<D<3/2$，$g_N,b_N$ 的正规变化指数分别为 $-q,-D$。用 $N$ 表每物理单位的格步数，取
$$
        Z_N(f)=\frac1{N^3\sqrt{g_N}}\sum_i f(i/N) z_i,\qquad
        U_N(f)=\frac1{N^3 b_N}\sum_i f(i/N) z_i^2 .
$$
$Z,U$ 是[联合欧氏极限](../integrated.md#两种情形)。给定开集 $O$，只问 $f\in C_c^\infty(O)$，实窗。任选一根单位轴 $e_\psi=(\cos\psi,\sin\psi)$，给出 $O$ 内全部 $|e_\psi\cdot s_i|$，等价于给出
$$
      V_{\psi,i}=\cos(2\theta_i-2\psi)=2|e_\psi\cdot s_i|^2-1 .
$$
另在 $O$ 内读
$$
          Y_i^a=\sqrt{t_i}\frac{N^{-3/2}}{\sqrt{g_N}}s_i^a+W_i^a,
                     \qquad t_i\ge t_*>0 ,
$$
$W$ 为独立标准高斯，与真自旋独立。$t_*$ 允许随 $N$ 变。记 $L_\psi$ 为关于该轴的实反射矩阵，$L_\psi z=e^{2\mathrm i\psi}\bar z$。则下列结论成立。

* 仅用第 $a$ 色报告和 $V_\psi$，可估计 $(L_\psi Z_N(f))^a$，误差平方均值至多
$$
                       C_f\left(N^{-c}+\frac1{t_*\log N}\right).     \tag{1}
$$
    两色白表同给时由 $L_\psi^2=I$ 得两色磁窗。给定振幅后估计量对报告是线性的。
* 在连续极限，取 $V_\psi=\operatorname{Re}(e^{-2\mathrm i\psi} U)$。在 $O$ 内给 $V_\psi$ 和单色 $Y^a=\sqrt t\,Z^a+W^a$，$t>0$ 任意固定，$W^a$ 是独立白噪声。可在所给资料的完备事件域内精确恢复 $(L_\psi Z)^a$。特别地，**取 $\psi=\pi/4$，仅 $V_{\pi/4}=\operatorname{Im} U$ 和 $Y^1$ 即决定整份 $Z$**。先恢复 $Z^2$，再用 $V_{\pi/4}$ 与这个无噪声的第二色恢复 $Z^1$。更一般，第一色报告只要 $\sin(2\psi)\ne0$ 即够，因为已恢复的实行向量是 $e_1^\top L_\psi$，再乘 $L_\psi$ 回到 $e_1^\top$。
* 在格点上，同一单色几何也可作两次估计。取同一幅度下界且 $t_*\log N\to\infty$，两色平方误差均趋零。第二次先用固定物理宽度的光滑核，最后才让这个宽度趋零。并未把 (1) 的速率用于第二次随格距收缩的窗。

## 真二荷的单个壳

取非负光滑概率密度 $\varphi$，支在 $1<|x|<2$ 内。记 $w_r(v)$ 为 $\varphi(v/r)$ 在格点归一后的概率，$r$ 充分大。用[无限臂一访](../drift/cone.md#小锥和两端)的确定系数
$$
       A(v)=\lim_{|y|\to\infty}E[z_v^2\bar z_0\bar z_y]/G(y),
        \qquad T_{i,r}^\psi=\sum_v w_r(v)\, V_{\psi,i+v}/A(v).
$$
由[全尺度近纪录](../pole/history.md#结论)，$A(v)\asymp b_r$ 在此壳上一致。先证明对 $r\le c_0 N$ 有
$$
 \boxed{\quad
 \left\|\frac1{N^3\sqrt{g_N}}\sum_i
              2 f(i/N)T_{i,r}^\psi z_i-L_\psi Z_N(f)\right\|_2
                                      \le C_f(r/N)^c.
       \quad}                                                       \tag{2}
$$
常数可取一致于 $f$ 的支撑和一阶范数有界的族。

展开 $2V_{\psi,i+v} z_i$，得 $e^{2\mathrm i\psi}\bar z_{i+v}^2 z_i$ 和 $e^{-2\mathrm i\psi} z_{i+v}^2 z_i$。前者除以 $A(v)$ 应换成 $e^{2\mathrm i\psi}\bar z_{i+v}$，后者应删去。记两项合计的误差按 $w_r$ 平均为 $E_{i,r}$。当 $|i-j|_\infty=R\ge 32r$ 时，在最大坐标方向的中点附近取整格镜面，两端所有标签距面均与 $R$ 可比。由[反号强降阶 (4)](../pole/lower.md#真格点二荷的相对降阶)，前项之差的反射范数至多
$$
                         C\sqrt{g_R}\, d_R/d_r .
$$
后项用[同号的乘积上界 (2)](../../embedding/association/harmonic-fold.md#同号的乘积上界)，其反射范数平方在除以 $A(v)^2$ 前至多 $4 C b_R^2 g_R$，只须把点对的反射平方与单根的反射平方相乘。故由 $D>q$ 和正规变化，
$$
          |E[E_{i,r}\overline{E_{j,r}}]|
                         \le C g_R(r/R)^{2c_1}                       \tag{3}
$$
对某个 $c_1>0$ 成立。取 $2c_1<3-q$，在 $R\le C_f N$ 求和并除回磁窗单位的平方，贡献至多 $C_f (r/N)^{2c_1}$，必要时略减 $c_1$。

对 $R<32r$，平移固定 $i$，在整个近区有
$$
                \sum_{j:\,R<32r}|E[E_{i,r}\overline{E_{j,r}}]|
                                \le C r^3 g_r .                    \tag{4}
$$
确实两个乘积项共有两枚一荷 $i,j$ 与两枚二荷 $i+v,j+w$，每枚二荷已除以 $A\asymp b_r$。用[逐腿最近距离 (2)](../row.md#各点分别按最近距离定标的一荷二荷联合界)并在 $r$ 单位求和，$w_r\le C r^{-3}$。四个位置以 $i$ 固定后，其余位置的和除 $r^9$ 有一致的可积上盖，即[最近点有向图](../integrated.md#最近点有向图)所用的核。每枚腿的奇异指数至多 $D+\epsilon<3/2$，每个二环可积，含固定根的树由其余叶子起求和，或将 $i$ 也平移平均在一只 $r$ 盒中后用四点体积界。于是只剩两枚普通单位 $g_r$ 与 $j$ 的体积。含替代单根的项同理，删去未用的坐标即可。这给出 (4)，归一后至多为 $C_f (r/N)^{3-q-\epsilon}$。

最后对替代项将 $\bar z_{i+v}$ 换回 $\bar z_i$，在求和中平移 $f$ 即可。由二点盒和及一阶导数，二阶范数代价至多 $C_f r/N$。合并得到 (2)。

## 同一份报告反复使用

若 $r,r'$ 是二进半径，
$$
     |E[T_{i,r}^\psi T_{i,r'}^\psi]|
          \le C\left(\min(r,r')/\max(r,r')\right)^{c_2}.             \tag{5}
$$
相近半径用二荷二点的局部可积性。$r'\ge 8r$ 时两壳间距与 $r'$ 可比，直接得 $C b_{r'}/b_r$。选取 $\log N$ 量级的二进半径，例如 $N^{1/4}\le r\le N^{1/2}$，以 $\overline T_i$ 表这些 $T_{i,r}^\psi$ 的算术平均。由 (5)，$E|\overline T_i|^2\le C/\log N$。所需估计量就是
$$
            \sum_i 2 N^{-3/2} f(i/N)\,\overline T_i\,Y_i^a/\sqrt{t_i}.
$$
磁场部分按 (2) 用三角不等式。噪声部分先固定真场，方差恰为 $\sum_i4 N^{-3}f(i/N)^2|\overline T_i|^2/t_i$，故有 (1)。所有振幅读数只在测试支撑的 $O(N^{-1/2})$ 物理邻域内。不同半径使用的是同一份噪声，平方小量来自真二荷壳之间的弱相关。

## 连续的恢复式

在壳的固定形状上一致有
$$
             A(v)/b_r\longrightarrow c_A |v/r|^{-D},\qquad
                       c_A=\gamma/\sqrt{c_2^{\,\rm split}}>0 .
$$
这里 $\gamma$ 和 $c_2^{\,\rm split}$ 是[强降阶 (1)](../pole/lower.md#远端常数)和[真二荷识别 (1)](../pole/harmonic.md#结论)中的常数。为证此限，先把无限臂换为距 $v$ 约 $Br$ 的一枚固定远腿，$B$ 充分大。用[一访三角 (2)](../drift/cone.md#小锥和两端)，除以 $b_r$ 的误差至多 $C g_r d_{\lfloor Br\rfloor}/b_r\le C B^{-\epsilon}$，有限腿分母用从 $v$ 到远腿的 $G$。先按联合分离极限送 $r\to\infty$，再用所引强降阶送 $B\to\infty$ 即得。

取物理半径 $u>0$，在 $O$ 内定义
$$
     T_u^\psi(x)=
      \frac{u^D}{c_A}\,
         V_\psi\left(u^{-3}\varphi((\,\cdot-x)/u)
                             |(\,\cdot-x)/u|^D\right).
$$
这是光滑随机函数。对固定 $u$，取 $r=\lfloor uN\rfloor$。上述系数极限和 $b_r/b_N\to u^{-D}$ 将 (2) 传为
$$
      \|2 Z(f T_u^\psi)- L_\psi Z(f)\|_2\le C_f u^c .              \tag{6}
$$
具体地，平方展开中只有至多两枚一荷和两枚二荷，固定形状的权一致收敛到所写光滑核，在所有变量的体积上由[联合欧氏矩收敛](../integrated.md#最近点有向图)作支配。普通随机分布作用在这里的随机光滑测试上也给同一积分，可先对光滑双变量核用有限和逼近。相同方法传递 (5)。在任意趋零的一串连续二进半径上取前 $m$ 项的平均 $\overline T^{(m)}$，壳均留在 $O$ 内。则
$$
          2t^{-1/2}Y^a(f\overline T^{(m)})
                 \longrightarrow (L_\psi Z(f))^a
                      \qquad\text{于 }L^2 .
$$
先给定磁场，独立白噪声项的二阶矩为 $O_f(1/(tm))$。由可数稠密测试族得到整个开集上的可测性。恢复后的分量再按 (6) 不带噪声地做一次，即得所说的单色结论。

格点单色的第二次使用，可先固定 $u$，将 (6) 左侧的光滑双变量核按任意精度换成有限个紧支光滑张量积。由同一联合欧氏矩界，逼近误差可在二阶范数中控制。每个二荷窗可由所给 $V_{\psi,i}$ 直接求和，另一槽的已恢复磁窗用 (1)。若需将二阶误差乘随机二荷读数，可先将该读数截到固定大数，再由四阶矩控制真实乘积的尾。先送格距，再放开截断和有限和，最后送 $u\downarrow0$ 即给定性恢复。

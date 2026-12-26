# 活动腿到任意强度全色报告的算子收敛

**研究推导，待复核。** 在[首达前缀](prefix.md#试验和结论)的三维最近邻球面、固定有限 $N\ge3$、偶周期磁化率端点及该温度的周期热力学极限、W、可积二荷纪录下，取平面反射 $\theta$。取 $D$ 为未动侧与该面有固定相对间隙的长方盒，$n=R^3$，$Y_i=\sqrt{2/(n g_R)}s_i$，$X_i=\sqrt2s_i$。反射后的两个端窗选成同一窗，正侧用 $Y^1(f)$，$f_i=1/\sqrt n$ 于 $D$，负侧起窗 $w=\theta f$，也带同一归一。按 $w\to f$ 普通桥抽取入步首达前缀 $\omega$，边缘为 $\mathcal B$，不预读终点。与[入口密度的反射积分](../overlap/inside.md#开侧的势)一样，周期对面也属于分界。当前图 $q$ 在未动侧仍有全半径。记
$$
     X=X_y,\qquad a=\langle X^1 Y^1(f)\rangle_q,\qquad
         p_i=\langle X^1Y_i^1\rangle_q/a,\qquad
     V=V(w,f)\asymp1 ,
$$
其中 $y$ 为活动点，$p$ 为端点列。前缀边缘 $d\mathcal B=a\,d\nu/V$，$\nu$ 为裸首段测度。用 $K$ 表初图所有颜色的协方差。

## 结论

在当前图抽自旋，给 $H=\sqrt T Y+\xi$，$T$ 为任意固定正数，$\xi$ 为独立标准高斯。写 $H_*=\sqrt T Y_*+\xi$，$Y_*$ 是协方差 $K$ 的中心高斯，独立于前缀及噪声。令 $p_\alpha$ 表将 $p$ 放在第 $\alpha$ 轴的列，置
$$
       z_\alpha(\omega,H_*)=\sqrt T\,p_\alpha^{\mathsf T}
                                      (I+T K)^{-1}H_* .
$$
对任意实可分 Hilbert 空间值的可测函数 $g$，$\|g(H)\|\le1$，有
$$
  \boxed{\qquad
  \sup_g\int\left\|
       a^{-1}\langle X^\alpha g(H)\rangle_q
           -\mathbb E_* z_\alpha(\omega,H_*)g(H_*)\right\|^2
                              d\mathcal B(\omega)\longrightarrow0 .
         \qquad}                                                     \tag{1}
$$
括号内也对噪声取平均，目标空间可随格距变化。$g$ **不能依赖 $\omega$**。允许先作同一套自适应线性报告再检验全部历史，只需规则也不使用前缀，且总精度至多 $T I$。等价的双线性形式可以将括号内与任意前缀可选的向量 $\chi(\omega)$ 作内积再积分，要求 $\int\|\chi\|^2d\mathcal B\le1$。还可合并任意固定数目的这种检验。

此式给的是条件**分子**，因此没有[当前图密度的二次修正](shape.md#结论)。若只给出前缀的固定有限值压缩再读整盒，允许检验依赖该压缩值。此时可逐个读出后验分子，见末节。没有将 (1) 的上确界移入前缀积分。

## 反射给出二阶算子界

对只读 $D$ 自旋的 Hilbert 空间值函数 $F$，置
$$
              \mathcal R_\alpha F(\omega)=a^{-1}
                                      \langle X^\alpha F(Y)\rangle_q .
$$
初图均值用 $\mathbb E_0$ 表示。有限周期上，
$$
     \boxed{\qquad
       V\int\|\mathcal R_\alpha F\|^2 d\mathcal B
              \le\mathbb E_0\langle F(Y),F(\theta Y)\rangle
              \le\mathbb E_0\|F(Y)\|^2 .
         \qquad}                                                     \tag{2}
$$
为证，用 $\chi$ 作对偶。将 $a$ 消去，按[向量值首达端](../continuation/predict/mirror.md#向量值的首达端)在原图左侧放入裸权 $dR_\omega$ 及 $X^\alpha$，乘 $\chi(\omega)$ 后积分。这里 $dR_\omega$ 含改边权和径向因子。左侧的反射平方恰为
$$
          V\,\mathbb E_{w\to f}\langle
                 \chi(\omega),\chi(\omega^{\rm rev})\rangle .
$$
$\omega^{\rm rev}$ 表从右端反读至首次到面再作反射。两段分别扣在不交开侧，中间余图两端接成唯一一根桥。首达恰为同一枚停留时，两侧都没有扣那枚停留，仍然一一恢复。故由相同的边缘，左侧平方至多 $V\int\|\chi\|^2d\mathcal B$。对两侧用反射 Cauchy 并除以 $V$，再取对偶即得。可先对有界有限维测试作证，二阶逼近给一般情形。

取 $F=Y^\alpha$ 得 $\mathbb E_{\mathcal B}\|p\|^2\lesssim1$，因镜像对角和有界。事实上 $\|p\|^2$ 一致可积。将空间投到定标边长约 $2^{-m}$ 的固定格胞常数，记正交投影为 $P_m$，余投影为 $Q_m$。则
$$
             \lim_{m\to\infty}\limsup_R
                    \mathbb E_{\mathcal B}\|Q_m p\|^2=0
$$
由 (2) 和跨面核的连续性，见[端点列 (6)](column.md#先验列和末图的控制)。而 $P_m p$ 的二范数受只依赖 $m$ 的常数控制，因 $p\ge0,\ p^{\mathsf T}f=1$。故所述一致可积性成立。

## 固定阶位置表的平方收敛

以 $T_l^*(p_\alpha)$ 表在 $r=0$ 取
$$
        (p_\alpha^{\mathsf T}r)\exp(r^{\mathsf T}K r/2)
$$
的第 $l$ 阶导数张量。则每个固定 $l$ 有
$$
          \int\|\mathcal R_\alpha Y^{\otimes l}
                              -T_l^*(p_\alpha)\|_{\rm F}^2
                                  d\mathcal B=o(1).                 \tag{3}
$$
这里 $\mathcal R_\alpha Y^{\otimes l}$ 指 $\mathcal R_\alpha$ 作用在函数 $Y\mapsto Y^{\otimes l}$。先取全槽都是固定胞投影 $P_m$。此时[当前图活动腿 (1)](defect.md#结论)已经给出依概率比较。取格胞单位基以后，每个系数有一致高矩。确实把活动腿接上一个格胞槽，端点权的绝对值至多 $C_m f$，所剩位置矩是给定前缀和这一真端的末图矩。用[末图位置表 (8)](prefix.md#全部实色)及条件 Jensen 即可。比较项只用胞投影后的端点列，也有此界。故固定胞上的比较已经在二次均值成立。

对实际张量在第一槽投到余空间 $Q_m$，逐色作用。其二次均值由 (2) 上控为
$$
       V^{-1}\mathbb E_0 \langle Y,Q_m\theta Y\rangle
                                    \langle Y,\theta Y\rangle^{l-1}.
$$
$l\ge1$。在先格距后 $m$ 的两次极限下此式趋零。具体地，固定 $m$ 时，上式按[镜像重叠的积分](prefix.md#前缀可见的磁核)可换成共同高斯极限。每个位置变量至多出现两枚腿，同一编号的两枚在镜面两侧，配对乘积由 $2\rho<3$ 一致可积。高斯下第一因子的二次均值趋零，因跨面核连续且普通核在余空间的平方尾趋零，另一因子的二次均值有界。故任意一槽在高模的部分都可删去。比较项中每个 Wick 乘积也只有一枚 $p_\alpha$，由端点列及 $K$ 的平方尾给出同样结论。由此证 (3)。

## 任意强度的检验

在 $T'>T$ 先读完整报告，两次用同一降精度概率核。记 $J$ 为 $g$ 通过该核取条件平均后的函数。在匹配高斯的 $T'$ 报告下取由 Hermite 次数至多 $l$ 得到的截断 $J_l$。则
$$
 \begin{aligned}
       \|J_l\|_{L^2(*)}&\le1,\qquad
                \|J-J_l\|_{L^2(*)}\le q^{l+1},\\
       \limsup_R \|J-J_l\|_{L^2(0)}&\le q^{l+1},\qquad q<1 .
 \end{aligned}                                                       \tag{4}
$$
第二行用的是**初图**加独立报告。第一行因两份白化后高斯报告的最大相关不超过
$\sqrt{T(1+T'\|K\|_{\rm op})/[T'(1+T\|K\|_{\rm op})]}$。第二行由[初图报告的总变差](../replica/noise.md#结论)和 $J_l$ 在两种报告律下的一致第四矩得到。具体地，匹配高斯下的任意固定次 Hilbert 空间值多项式可逐坐标用超收缩后按平方求和。初图报告相对纯噪声有一致的[似然正矩](../fock/renyi.md#尺度和结论)，纯噪声相对匹配高斯有一致二阶密度矩，故取略高的固定指数后用 Hölder 即可。界只依赖 $l$，没有目标维数。

将 $J-J_l$ 先对报告噪声取平均，由 (2)、(4)，实际活动端的代价在 $L^2(\mathcal B)$ 至多 $C q^{l+1}+o_l(1)$。比较项中将 $z$ 改成 $T'$ 的版本，再用高斯降精度核恰得原 $z$，因为它是高斯平移的对数导数。其截断代价由 Cauchy 和 $\|p\|$ 的二次均值作同样控制。固定 $l$ 时任意此类多项式的积分差在 $L^2(\mathcal B)$ 趋零，由 (3) 即可。具体地，白化 $T'$ 报告后的 Hermite 张量生成函数先平均独立噪声，得到
$$
       e^{-T' r^{\mathsf T} K r/2}\,
                       e^{\sqrt{T'}r^{\mathsf T}Y},
       \qquad r=(I+T'K)^{-1/2}u .
$$
第一因子的定阶张量范数只用 $T'\|K\|_{\rm F}$，白化是压缩，高斯位置张量正是同一式中以 $T_j^*(p_\alpha)$ 替换相应次数。按 Hilbert 系数平方求和并作 Cauchy 即得。最后放开 $l$ 就证明 (1)。

若另取一个与活动点相乘的固定阶位置张量，将其与依赖报告的单位张量 $g(H)$ 收缩后使用 (1) 仍成立，还可同时乘 $e^{b^{\mathsf T}Y}$，$b$ 为预定有界二范数的实列。比较端用相同的高斯平移微分。为证，另给一份独立噪声的报告 $Z=Y+\xi'$。在测试中用
$$
        e^{b^{\mathsf T} Z-|b|^2/2}\,
                   H_j(Z-b)
$$
代替 $e^{b^{\mathsf T}Y}Y^{\otimes j}$，$H_j$ 为标准 Hermite 张量。先按 $\xi'$ 取期望即得待测量。和 $g(H)$ 收缩后，在两份纯噪声下有全部统一固定高矩，先对 $Z$ 用高斯平移和固定阶超收缩。故在初图和匹配高斯两律也有固定第四矩，用与 (4) 同样的换测度。可统一按模截断，尾部在活动端用 (2)，在比较端用 Cauchy 控制。两份报告只须合并为精度 $T+1$，保留一份纯噪声即可。至此原证明对截断后的检验适用。

## 压缩前缀的条件均值

令 $J(\omega)$ 是任意固定有限值域的前缀报告，先不另加实场。保留 $J$ 再看 $H$，用真实试验 $\mathcal B$ 乘每份当前图的报告律。设
$$
       \overline z(J,H)=\mathbb E_{\mathcal B}[z_\alpha(\omega,H)\mid J],
       \qquad
       \overline W(J,H)=\mathbb E_{\mathcal B}[W_T(\omega,H)\mid J],
$$
都在固定 $H$ 处只对前缀平均，$W_T$ 用[全色密度 (1)](shape.md#结论)，稀少前缀改为一。于是
$$
        \mathbb E[X^\alpha/a\mid J,H]
                   -\overline z(J,H)/\overline W(J,H)
                                 \longrightarrow0
                                    \quad\text{依实际报告概率}.      \tag{5}
$$
确实对 $J$ 的每一格用指示函数作 $\chi$，(1) 给出分子对任意有界测试的比较，故在匹配高斯报告律乘 $J$ 的原边缘下，两个分子密度的绝对差积分趋零。分母用全色密度的同一结论。因 $\overline W$ 有正下界，$\overline z$ 在匹配高斯的二次均值有界，取商即得 (5)，由分母一致可积传到实际报告律。同样可作给定 $J,H$ 后的任意固定阶完整位置张量比较，直接选择误差方向为测试并使用额外报告。这里以每份前缀的原 $a$ 归一以后才取条件期望。

# 比较有界实时间相位足以给出精确三次上界

**条件定理，研究推导待复核。** 用[有界局部测量](witness.md)的真实 GG 固定质量、任一单侧真空。假设固定欧氏磁窗的真空二阶矩有界。XY 侧取[一次切线及尺度变换](strand.md#为何-8-是自旋侧的上界)的输入，尤其 $c_*>0$。本页把大面积原能带检验改成**一个实时间局部酉**的格网平移平均。实时间窗固定后才送 $R$，没有让时间核的尺度随 $R$ 改变。

## 检验

记 $\Lambda_n=\{0,\ldots,n-1\}^2$，$n$ 沿二幂，$P_R(E,n)=\mathbf1_{\{K_R\le E n^2\}}$。取固定实 $f\in C_c^\infty((-1/2,1/2)^2)$，$u$ 为紧支非负单位时间核，可只取 Gevrey 阶在一与二之间。设
$$
        Y_z=\alpha_{0,z} X_R(u f),\qquad
        \epsilon_z=(-1)^{z_1+z_2}.
$$
给 $\theta>0$，在真空磁通子空间读
$$
 \begin{aligned}
     D_R(\theta;E,u,f)
       &=\limsup_n\left\|P_R(E,n)\,
            \frac1{n^2}\sum_{\Lambda_n}(1-\cos(\theta Y_z))
                                                  \,P_R(E,n)\right\|,\\
     L_R(\theta;E,u,f)
       &=\limsup_n\left\|P_R(E,n)\,
               \frac1{n^2}\sum_{\Lambda_n}\epsilon_z\sin(\theta Y_z)
                                                   \,P_R(E,n)\right\|.
 \end{aligned}
$$
在 XY 的磁空间作相同定义，用 $D_{\rm X},L_{\rm X}$ 表示。采用下列单向比较，均可放宽 GG 侧为整个扇区空间上读的上界。

* 对固定的大 $E$ 及每个 $u,f$，在 $0<\theta<1$ 几乎处处，
    $$
           \limsup_{R\to\infty}D_R(\theta;E,u,f)
                            \le D_{\rm X}(\theta;E,u,f).
                                                                    \tag{1}
    $$
    $E$ 只须达到[固定面积能量门槛](witness.md#低能带中的试态)。也可直接用小 $\theta$ 的平均上极限趋零，见下文。
* 对每个正有理数 $E$，只在一列分别坐标偶、非负、单位积分且 $\int f^3\to1$ 的横窗上，对每只 $f$ 用一列支撑缩到时间零的固定 $u$。对每组 $(E,u,f)$ 要求
    $$
          \liminf_{\theta\downarrow0}\ \limsup_{R\to\infty}
                     \theta^{-1} L_R(\theta;E,u,f)
             \le \limsup_{\theta\downarrow0}
                    \theta^{-1} L_{\rm X}(\theta;E,u,f).
                                                                    \tag{2}
    $$
    因此每组只问 $\theta$ 的一列正值上的比较也可。

则 (1) 蕴含 $g(h)=O(h^3)$，两项合用给
$$
                \boxed{\qquad
                  \limsup_{h\downarrow0}g(h)/h^3\le c_* .
                   \qquad}                                         \tag{3}
$$
这要求特定面积能带内的平移平均上界，未从固定个磁通酉的真空配对收敛推出。能带中所有向量的任意局部态都不必预先识别为磁空间中的态。

## XY 的相位

先证固定 $u,f$ 时，在 XY 的任意单位向量 $\psi$ 上有
$$
          \sum_{\Lambda_n}\langle |Y_z|^{4/3}\rangle_\psi
                             \le C_{u,f}(\langle H\rangle_\psi+n^2).
                                                                    \tag{4}
$$
以下 $Y_z$ 暂在 XY 上用。对 $S\subset\Lambda_n$，任意 $a\ge1$ 及 $|c_z|\le a$，有
$$
       \left|\left\langle\sum_{z\in S}c_z Y_z\right\rangle_\psi\right|
                        \le C_{u,f}(\langle H\rangle_\psi+a^3|S|).
                                                                    \tag{5}
$$
把 $u$ 改为 $u'$ 也可。确实用[静态一次切线](../match/spin.md#法向一步)及[交错阵列的证明](strand.md#为何-8-是自旋侧的上界)，把 $c_z/a$ 放在对应空间胞，把支撑放大 $W=C a$。静态分块中只计及遇到该批支撑的分块。固定[切出侧壁的参数](../insertion/width.md#切出带侧壁的长方盒)，每单位时间只需 $O_f(W^2|S|)$ 的体积，单胞振幅和两阶导数上界都统一。横镜两份分开，增压上界只求常数，故一次切线给 $H+C W^2|S|$ 的型上界。按尺度变换乘 $W$，系数 $C$ 可先取足够大使分块有效，便得时间零的 (5)。最后作实时间平移平均。

由 (5)，令 $S=\{z:|\langle Y_z\rangle_\psi|>v\}$，$c_z$ 取与期望同号、大小为 $a=c\sqrt v$，对充分大 $v$ 及充分小的固定 $c>0$ 得
$$
                  |S|\le C v^{-3/2}\langle H\rangle_\psi .
$$
积分后 $\sum_z|\langle Y_z\rangle_\psi|^{4/3}$ 有 (4) 的界。为把绝对幂放进期望，只须让支撑严格类空分离，可先分固定个颜色。参照[同时测量](../dopant/moment.md#同时测量的能量账)，但这次取实 Schwartz 函数 $\chi$，$\|\chi\|_2=1$，**Fourier 支撑**在 $[-1,1]$。对一色用
$$
                    M_y=\prod_z\chi(Y_z-y_z).
$$
由[实时间酉群](../insertion/strong.md#酉群和强交换)，可在光滑域上沿 $e^{it\sum \xi_z Y_z}$ 求能量导数。对 $|\xi_z|\le1$，由 (5) 的 $u'$ 版本和 Gronwall，$|t|\le1$ 时能量至多 $C(\langle H\rangle_\psi+n^2)$。以核心及下半连续性延至能量型域。故向量 Plancherel 给
$$
      \int\|M_y\psi\|^2dy=1,\qquad
      \int\|H^{1/2}M_y\psi\|^2dy
                                 \le C(\langle H\rangle_\psi+n^2).
$$
在测后归一化向量上，$\langle |Y_z|^{4/3}\rangle$ 至多为
$C(|\langle Y_z\rangle|^{4/3}+\langle |Y_z-y_z|^{4/3}\rangle)$。
谱乘子平滑保证测后向量在所测算子的定义域内。第二项以原测后质量积分即 $\int |x|^{4/3}|\chi(x)|^2dx$，第一项对每份测后态用上面的期望和式。对各色相加得 (4)。这一步只要求旋转时各系数有统一上界。

由 (4) 立即有
$$
     D_{\rm X}(\theta;E,u,f)\le C_{u,f}(1+E)\theta^{4/3}.
$$
对 $\sin(\theta x)/\theta-x$ 用 $C\theta^{1/3}|x|^{4/3}$。由[自旋侧交错荷上界 (9) 的证明](strand.md#为何-8-是自旋侧的上界)，对任意充分大固定 $s$，
$$
       \limsup_{\theta\downarrow0}\theta^{-1}
                                 L_{\rm X}(\theta;E,u,f)
          \le E/s+s^2(c_*\textstyle\int |f|^3+o_{s\to\infty}(1)).
                                                                    \tag{6}
$$
该处使用时间零的型上界，因能带在时间平移下不动，非负平均保持它。特别 $o(1)$ 对所有 $E,u$ 一致，只需固定 $f$。

## 偶部比较给所有静态上界

若[坏态检验 (1)](witness.md#结论)发生，对其给出的 $E,u,f$，在每个充分大的 $R$ 以及这份 $R$ 的充分大 $n$ 上，选一个带内态达到其中的正下界的一半。对任意固定 $0<d<1$，其平移平均下，
$$
   \frac1d\int_0^d(1-\cos(\theta x))\,d\theta
            =1-\frac{\sin(dx)}{dx}\ \ge\ \tfrac12
                                      \qquad(|x|\ge2/d).
$$
故沿所给列，$D_R$ 在 $[0,d]$ 上的平均有固定正下界，先对 $n$ 再对 $R$ 用有界函数的反向 Fatou。范数为向量二次型的上确界，关于 $\theta$ 下半连续，故读数可测。这与 (1) 及 XY 上界矛盾。实际上只需
$$
        \lim_{d\downarrow0}\limsup_R
                   d^{-1}\int_0^d D_R(\theta;E,u,f)\,d\theta=0 .
$$
因此 $g(h)=O(h^3)$。

还得到对[所有光滑横窗的上确界](witness.md#同时控制所有较小长度)
$$
              \sup_{\rho>0} B_\rho^*(s)\le C\Phi(s)
                                \quad(s\in\mathbb R).               \tag{7}
$$
确实若所有正剂量的左端都为无穷，[坏态构造](witness.md#同时控制所有较小长度)原样适用，仍违反 (1)。故某个正剂量有统一上界，按该页 (2) 的放大与细分即可。由此，(3)–(8) 的诸项估计在该页可以取一个固定的正 $s$，亦即 ($s$ 因子吸入常数后) 普通未缩小的磁通在任意固定面积能量带上有一致的格网平均三半次绝对矩界。

## 奇部比较保住常数

固定 (2) 所用的一枚 $f$ 及任意充分大 $s$。令 $F=f_n$ 是[静态交错表](strand.md#静态阵列)，$L=K_R-sQ_R(F)$，取 $E_0$ 足够大使
$$
      E_0>\sup_R 4 B_R(2s;f)+1
$$
且为有理数，这是 (7) 的推论。可以直接在能量 $K_R\le E_0 n^2$ 下取[近极大态](witness.md#低能带中的试态)。为了精确扣除能量，先在 $s$ 的右邻近可微处取 (2) 式的[窄带态](strand.md#切一条原能带)，再把可微点送回 $s$。具体地，对每个固定 $R$ 选 $s_n\downarrow s$ 的可微点，取得足够缓慢，使所选单位向量 $\psi_n$ 满足
$$
     \langle L\rangle_{\psi_n}=-n^2 B_R(s;f)+o(n^2),
            \qquad \|(K_R/n^2-e_R)\psi_n\|\to0 ,
$$
且 $K_R/n^2$ 的谱支撑在 $e_R+o(1)$ 的窄带。这里 $e_R=s B'_{R,+}(s;f)-B_R(s;f)\le B_R(2s;f)$，因右导数由右割线控制。收缩的宽度可以依赖 $R$。

由[开关功及实时间下界 (6)](witness.md#低能带中的试态)和 (7)，对每个 $\varepsilon>0$ 可取支撑足够小的一份固定 $u$，使
$$
       \liminf_{n\to\infty} \frac{s}{n^2}
              \sum_{z\in\Lambda_n}\epsilon_z\langle Y_z\rangle_{\psi_n}
                          \ge B_R(s;f)+e_R-\varepsilon .
$$
此时 $u$ 可依赖 $f,s,\varepsilon$，与 $R$ 无关。用 (7) 后的三半次矩，左边将 $Y_z$ 换成 $\theta^{-1}\sin(\theta Y_z)$ 的误差至多 $C_{u,s,f,E_0}\sqrt\theta$。

选 $R\to\infty$ 达到 $\limsup B_R(s;f)$，并抽取 $e_R\to e$。任给 $e<E\le E_0$ 的有理数 $E$，充分大 $R$ 和其后充分大 $n$ 的上述向量都落在 $P_R(E,n)$。于是
$$
       \limsup_R B_R(s;f)+e-\varepsilon
                    \le s\liminf_{\theta\downarrow0}\limsup_R
                               \theta^{-1}L_R(\theta;E,u,f)
                    \le E+s^3(c_*\textstyle\int |f|^3+o_s(1)).
$$
最后一步使用 (2)、(6)。送 $E\downarrow e$、$\varepsilon\downarrow0$。由[恒源与交错表 (1)](strand.md#静态阵列)，左边增压的上极限至少为 $s^3\limsup_{h\downarrow0}g(h)/h^3$。最后先送 $s\to\infty$ 再送 $\int f^3\to1$ 得 (3)。

若只给 (1)，除三次阶和 (7) 外，还可使用同一位置平均测量取得每个固定实时间窗的一致可积性。比较 (2) 关心的是其中一个有界奇部的**最优**平均量，它没有由真空酉群的强收敛自动给出。

# 不孤立的质量壳上读取光滑速度窗的磁通

**研究推导，待复核。** 接[点单极散射](../lattice/scattering.md)及[光滑速度窗](../lattice/velocity.md)。将后者的质量隔离要求去掉。代价是这里时间窗的增长幂取得较小。单壳结论不需要已有散射极限或靠近质量面的定量谱估计。

## 输入与结论

固定[齐次 GG 连续理论](../current/unique.md#结论)，实时间采用[共同能量域及局域性](../lattice/fullmass.md#结论)，使用[覆盖荷的局部交换子](../lattice/shifter.md#覆盖荷的局部作用)，平移约定 $U(s,x)=e^{isH+ix\cdot\mathbf P}$。对实际磁通 $J=*F/(2\pi)$ 真空二点的[质量测度 $\rho$](flux.md#结论)，假设
$$
                         \int_{[0,1]} M^{-1}d\rho(M)<\infty .       \tag{1}
$$
有隙配平点满足它。取一枚或若干枚正质量 $\mu$、算子荷 $d$ 的壳，单壳空间可取全部该质量的谱投影，不预设有限重数。对实 $h\in C_c^\infty(\mathbb R^2)$ 和紧支实 Gevrey 时间窗 $g$，$\int g=1$，令
$$
      \ell=|t|^\gamma,\quad 0<\gamma<1/2,\qquad
      Q_t=Q(\ell^{-1}g((s-t)/\ell),\,h(x/t)),\qquad
      v_\mu(p)=-p/\sqrt{\mu^2+|p|^2}.
$$
则对该质量面上的每个 $\psi$，
$$
        \boxed{\qquad
           \|e^{iu\overline{Q_t}}\psi
                   -e^{iud h(v_\mu(\mathbf P))}\psi\|\to0 ,
                     \qquad t\to\pm\infty .\qquad}                 \tag{2}
$$

收敛对 $u$ 在实紧段一致。若已有[相互分离的速度包散射](../lattice/scattering.md#时间窗口)，则该散射空间上也有
$$
        e^{iu\overline{Q_t}}\mathbb W_{\rm out/in}
               \ \longrightarrow\
              \mathbb W_{\rm out/in}
                     e^{iu\,d\Gamma(d\, h(v_\mu))}
                                \qquad\text{强}.                    \tag{3}
$$
每条腿用自己的质量和荷。多速度窗的有限个指数乘积同理。这里不要求把 $h$ 在速度集上分片取常数。没有证明无界生成元直接在固定散射态上收敛。若 $m_b>0$ 为底部原子，[单重性](endpoint-rank.md#结论)还说明对该质量只需一枚真单极的平移腿即可。

## 撤去真空和高能量转移

写 $T=|t|$。按[法向谱密度 (4)](flux.md#两种单场的能量界)，令 $\omega=\sqrt{M^2+|k|^2/T^2}$，则
$$
       \|Q_t\Omega\|^2
         =c_e^2\int d\rho(M)\int
            \frac{|k|^2|\widehat h(k)|^2}{2\omega}
             |\widehat g(\ell\omega)|^2\,\frac{d^2k}{(2\pi)^2}
                                  \longrightarrow0 .               \tag{4}
$$
这里 $k$ 已按 $T$ 乘过。低端以 (1) 支配，高端用时间窗下降和真空带界。若只要这一步，也可直接输入左端趋零。

取一枚固定空间局部场词 $X$，总荷 $d$，所有时间测试紧支 Gevrey、阶数在一与二之间。用 Schwartz 核作时空平移平均，取到一份转移支在紧集且能量转移在 $[\delta,D]$ 的近局域制备 $B$，$\delta>0$。$P_E$ 表能量不超过 $E$。按[升能算子的平方和界 (4)](../lattice/scattering.md#紧能量转移及统一范数)，
$$
        \left\|\int a(x)\alpha_{(s,x)}(B)\,d^2x\, P_E\right\|
                                     \le C_E\|a\|_2 .              \tag{5}
$$
该式的证明只用固定能带上的空间交换子范数可和及伴随降低能量，不需要壳孤立。$X$ 允许多槽，其连续性用[共同域上的乘积](../lattice/fullmass.md#结论)。

取平滑紧支于 $(-\delta/4,\delta/4)$、在零附近为一的实偶函数 $\chi$，置
$$
                   Q_t^\flat=\int\check\chi(r)
                                      \alpha_{(r,0)}(Q_t)\,dr.
$$
对每个固定 $E$ 及整数 $N$，
$$
                    \|(Q_t-Q_t^\flat)P_E\|\le C_{E,N} T\ell^{-N}.  \tag{6}
$$
确实按[先作平移再取差](../lattice/velocity.md#非零能量动量转移的尾)，时间测试作 $N$ 阶 Taylor 余项，较低阶非零次数的矩全消去，空间二范数只有 $O(T)$。也可用[逐带时间分部积分](../lattice/real.md#共同的实时间测试域)，时间测试差的任意固定阶导数一阶积分都为 $O_N(\ell^{-N})$，故带上增长可求和。这里 $Q_t^\flat$ 有紧能量转移，(4) 也给 $\|Q_t^\flat\Omega\|\to0$。

## 先在时间宽度大小的空间方块上冻结测试

记 $B_{s,x}=\alpha_{(s,x)}(B)$，$|s-t|\le C_0\ell$。定义
$$
                D_x=[Q_t^\flat,B_{s,x}]-d\,h(x/t) B_{s,x}.
$$
则有
$$
           \left\|\left(\int a(x)D_x\,d^2x\right)P_E\right\|
                          \le C_E\,\frac{\ell^2}{T}\|a\|_2 .        \tag{7}
$$
逐位置的交换误差直接乘波包的一阶积分会损失一个 $T$。即使用升能迭代，若按位置逐点算交换子，空间相交的半径仍有 $O(\ell)$。因此在边长 $\ell$ 的每个方块内先用一次 (5)，再在这些方块间用升能迭代。

将空间划成这样的方块 $C$，中心为 $x_C$。记 $a_C=a\mathbf1_C$，
$D_C=\int a_C(x)D_x\,d^2x$。先证
$$
         \|D_C P_E\|+\|D_C^\dagger P_E\|
                              \le C_E(\ell^2/T)\|a_C\|_2 .          \tag{8}
$$
截去 $B$ 的时空平移核在半径 $\ell$ 外的部分，也把 $Q_t^\flat$ 的额外时移限到 $|r|\le\ell$。误差在固定能带上至多 $C_{E,N} T\ell^{-N}\|a_C\|_1$。具体而言，按共同能量域的某个固定输出半范数，实平移保持所有能量权，局部词 $X$ 用另一输入半范数控制，$Q_t$ 的连续性费用至多 $C T$，因为时间窗各阶导数的一阶积分有共同 Gevrey 界。对伴随及任一固定长度的相同乘积也成立。$\|a_C\|_1\le\ell\|a_C\|_2$，可以用足够大的 $N$ 吸收。

取 $\phi_C$ 支在 $x_C$ 周围半径 $C_1\ell$，在内半径处为一，$C_1$ 足够大。截断后的交换子中可将空间测试换成 $h(\cdot/t)\phi_C$，因为差与 $B$ 保留部分中每一槽类空。若将前一因子冻结到 $h(x_C/t)$，按[覆盖荷的局部作用](../lattice/shifter.md#覆盖荷的局部作用)恰得 $d\,h(x_C/t)$ 乘该词。截去的 $\check\chi$ 积分尾仍是任意幂小。故将两个被截去的尾都恢复后，除上述小量外，$D_C$ 只剩
$$
 \left[Q_t^\flat(r_C),\int a_C(x)B_{s,x}\,d^2x\right]
        +d\int (h(x_C/t)-h(x/t))a_C(x)B_{s,x}\,d^2x,
                  \qquad r_C=(h(\cdot/t)-h(x_C/t))\phi_C .
$$
第一槽的记号表示只把 $Q_t^\flat$ 的空间窗换成 $r_C$。两算子均有固定紧能量转移，故乘积只需在稍大的固定能带上估计。由[空间窗的点时间界 (3)](../lattice/fullmass.md#两种线性场)，
$$
        \|Q_t^\flat(r_C)P_{E'}\|
           \le C_{E'}\|r_C\|_2\le C'_{E'}\ell^2/T .
$$
其余两份波包用 (5)，分别付 $C_E\|a_C\|_2$ 和 $C_E(\ell/T)\|a_C\|_2$。这给 (8)，伴随的估计相同。

转移支撑给 $D_C$ 仍升能至少 $3\delta/4$，上端也有固定界。故当 $r=|x_C-x_{C'}|\le C_2\ell$ 时，由 (8)
$$
           \|P_E[D_C^\dagger,D_{C'}]P_E\|
                      \le C_E(\ell^4/T^2)\|a_C\|_2\|a_{C'}\|_2 .
$$
若 $r>C_2\ell$，改在 $r/100$ 截断 $B$ 的时空平移和 $\check\chi$ 的实时间平移。选择 $C_2$ 足够大，使各方块、原支撑的时间宽度及偏移也落在这个范围。将两份 $Q_t$ 的空间测试分别截到相应中心周围半径 $r/6$ 以内，在半径 $r/10$ 内不改。类空性保证各自与对应 $B$ 的交换子不变，且两份截断误差算子相互类空。故
$$
           \|P_E[D_C^\dagger,D_{C'}]P_E\|
                \le C_{E,N} T^2\ell^2(1+r)^{-N}\|a_C\|_2\|a_{C'}\|_2 .
$$
所用 Hilbert 空间上界来自共同域连续性，不要求截断本身保持原能量转移。

近段每行只有常数个方块，远段取依赖 $\gamma$ 的足够大固定 $N$。由 Schur 界，$D_a=\sum_C D_C$ 满足
$$
          \|D_aP_E\|^2
             \le C_E(\ell^4/T^2)\|a\|_2^2
                             +\|D_aP_{E-3\delta/4}\|^2 ,
$$
因为伴随降低能量。负能量投影为零，有限次迭代就有 (7)。本式先对 Schwartz $a$ 使用，方块限制可在一阶及二阶范数中同时逼近，所需界只看二阶范数。

## 近似向量和酉极限

对壳质量 $\mu$ 取 $f\in C_c^\infty(\mathbb R^2)$，置
$$
 \begin{split}
     f_s(x)&=\int e^{-i p\cdot x-i s E_\mu(p)}
                                  f(p)\,\frac{d^2p}{(2\pi)^2},\\
     A_t(f)&=\int \ell^{-1}w((s-t)/\ell)
                               \int f_s(x) B_{s,x}\,d^2x\,ds ,
 \end{split}
$$
其中 $w$ 光滑紧支，积分一。由 (5) 有共同的固定能带界和固定紧转移。谱定理给
$$
          A_t(f)\Omega
           =f(\mathbf P)e^{it(H-E_\mu(\mathbf P))}
                  \widehat w(\ell(H-E_\mu(\mathbf P)))B\Omega
                   \longrightarrow f(\mathbf P)\Pi_\mu B\Omega ,
$$
$\Pi_\mu$ 为相应质量投影。$t$ 的两个方向均如此。无需乘任何不受控的收敛速度。上述极限向量张成壳上的稠密子空间，因为[开集场词的真空循环性](../lattice/wedgeall.md#分时稠密性与公共核心)给出局部词的稠密性，先取紧动量片并令转移乘子在该片的壳邻域为一即可。

对 $|s-t|\le C_0\ell$，有
$$
                   \|h(\cdot/t)f_s-(h(v_\mu)f)_s\|_2
                                 \le C_f(1+\ell)/T .
$$
确实对 $h$ 作 Fourier 展开，动量平移为 $k/t$。将 $E_\mu$ 展开到一阶，在相位上的误差为 $O(|k|^2/T)$，一次项将 $s/t$ 换成一再付 $O(|k|\ell/T)$，$f$ 的平移误差在二范数至多 $C|k|/T$。用 $\widehat h$ 的快降积分即得，速度符号由 $e^{-ip\cdot x}$ 决定。故合用 (5)、(7) 有
$$
           \|([Q_t^\flat,A_t(f)]-d A_t(h(v_\mu)f))P_E\|
                                              \longrightarrow0.     \tag{9}
$$
这里使用 $\ell^2/T\to0$。对 $f$ 在固定光滑紧族变化，上述误差一致。

单个或多个这样的升能包之积作用真空，输入和各段都在固定能带。先按 (6) 将作用在整个乘积上的 $Q_t$ 换成 $Q_t^\flat$，再按 (9) 移到右端，最后一项由 (4) 及固定带界消失。令
$$
       \Psi_t(u)=\prod_i
                  A_{i,t}(e^{iu d_i h(v_{\mu_i})} f_i)\Omega .
$$
则在每个实 $u$ 紧段有
$$
                      \|\partial_u\Psi_t(u)-i Q_t\Psi_t(u)\|
                                               \longrightarrow0 .
$$
对 $e^{-iu\overline{Q_t}}\Psi_t(u)$ 求导积分，得
$\|e^{iu\overline{Q_t}}\Psi_t(0)-\Psi_t(u)\|\to0$。单包据此及稠密性即得 (2)。因比较的是酉元，换成极限向量时无需付 $Q_t$ 的带范数。

在 (3) 中只须考虑各速度紧集互离的包积。原来的[时间窗口](../lattice/scattering.md#时间窗口)可取宽度为 $\epsilon T$，$\epsilon$ 充分小。将原窗口逐一换成本页的宽度 $\ell$ 不改变极限。确实相减后，把差包移到最右侧，两种宽度的空间非驻相尾和 $B$ 的平移尾都按 $T$ 任意幂小，其余支撑两两类空。到达真空后两种包同趋相同质量投影，其余包有共同固定带界。该比较也适用于每个 $u$，因为相位不改变速度支撑，且在紧段有统一的动量导数界。故 (9) 所给酉元近似传到散射空间，得到 (3)。

在底壳孤立时，[原证明](../lattice/velocity.md#结论)给任意 $0<\gamma<1$。本页的 $\gamma<1/2$ 来自波包方块内的电荷上界及冻结误差。

## 另一份静态充分条件

若可检验额外的无源真空条件，时间宽度还可增大。令 $p=p_1$ 和 $f_*$ 如[一枚静态压强](static-charge.md#一份无点源读数)，直接按当前物理坐标取压强。假设某个 $0\le\nu<1$ 及固定 $\epsilon>0$ 满足
$$
                    p(\epsilon f_*(\cdot/r))\le C r^\nu
                                       \qquad(r\ge1).               \tag{10}
$$
这是幅度**不**乘 $r^{-1}$ 的物理窗。则上文 (2)–(3) 可以用
$$
                              0<\gamma<\frac1{1+\nu}.
$$
确实按[反卷积和压强的凸性](static-charge.md#从固定形状到任意测试)，对固定盒中光滑半范数有界的形状 $f$，将 $\epsilon$ 换成小固定数即得 (10) 中同样的上界。反卷积先在原形状上做，再将每个平移量乘 $r$，费用不变。对幅度再乘 $r^{-\nu}$ 时，压强以常数为界。由[开板算子上界 (4)](static-charge.md#横向反射和长板)及该页的有限带反演，对任一固定 $E'$ 有
$$
           \|P_{E'}Q(f(\cdot/r))P_{E'}\|\le C_{E'}r^\nu .
$$

方块中的 $r_C$ 除以 $\ell/T$ 即是这种形状放大 $\ell$ 倍后的平移，令 $\phi_C$ 取固定形状即可。故在 (8) 把 $\ell^2/T$ 换成 $\ell^{1+\nu}/T$，远处仍用原估计，得到相应的 (7)。这里未从 (1) 推出 (10)。

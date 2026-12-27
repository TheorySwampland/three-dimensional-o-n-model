# 近共形的二点漂移与质量平方的首项消去

**研究推导，待复核。** 记号取[相对迹转移](relative.md)和[质量预解向量](resolvent.md)。$\Phi_n\to P$ 为三维自由 XY 的磁聚点，单位距归一磁二点，$P$ 为共形不动场，$\Delta=1/2+\delta$。取 $c_n\downarrow0$，$\sqrt{A(S_t\Phi_n)}\le C c_n e^{\nu|t|}$，$\nu>0$ 充分小。沿[可见方向 P40](../pulse/direction.md)的子列，记 $z$ 为除以 $c_n$ 后的维三标量，$\lambda=\lambda_z$ 为它与两枚磁腿的三点系数。这里 $c_n$ 也可仅趋零，不要求单调。

## 结论

写 $C_n(r)=\langle\Phi_n^1(0)\Phi_n^1(r e_1)\rangle,\ f_n(x)=\log C_n(e^x)$，并取
$$
      \delta_n=-\tfrac12(1+f_n'(0)),\qquad
                \dot u=s\partial_s u .
$$
则 $\delta_n\to\delta$。在 $s>0$ 内紧集上一致有
$$
 \boxed{\quad
     \frac{\dot d_n}{c_n},\ \frac{\dot d_{2,n}}{c_n}
                        \longrightarrow 2\pi\lambda,\qquad
     \frac{e_n}{c_n}\longrightarrow -6\pi\lambda .
          \quad}                                                    \tag{1}
$$
前两项允许任意固定阶导数。令
$$
     \mathcal L_{\eta,n}
        =(H+s)\big[Qg_s-(\eta-2)G_s g_s-2s G_s^2 g_s\big],
          \qquad
     \mathcal L_n=\min_\eta\mathcal L_{\eta,n}.
$$
各向量与算子均取于 $\Phi_n$。对任意内紧区间 $I\subset(0,\infty)$，
$$
 \boxed{\begin{aligned}
      \int_I \mathcal L_n\,ds
                 &\le\int_I\mathcal L_{\delta_n,n}\,ds=o(c_n),\\
      \liminf_n \inf_I\frac{\mathcal L_n}{c_n^2 S_{3,n}}
                 &\ge 2\left(\frac{1-\delta}{2-\delta}\right)^3
                                    (2\pi\lambda)^2 .
 \end{aligned}}                                                     \tag{2}
$$
特别 $\lambda\ne0$ 时有真实二阶代价。尚无同阶上界。沿 $S_t$ 方向 $s$ 要乘 $e^{-2t}$，所以 $d$ 的首阶速度是 $-4\pi\lambda$，正与[参照二点变分 (3)](../isolation/insertion.md#单磁腿附近)一致。

## 归一二点的任意阶响应

先说明[轨道导数 P39](../pulse/response.md#绝对积分与全部磁碰撞)在**分离二点**上可对位置求任意固定阶导数，右端改用相应常数。设两点为 $0,x$，$x$ 在避开原点的固定紧环中。对[绝对响应 (5)](../pairsector/orbit.md#绝对可积的归一响应)作分割，近某腿时把该腿平移到零，令 $y$ 是迹与它的相对位置。$r=|y|$ 小时，把该腿参考项与原三点合并，另一参考项在这一区域若有参考对的第二点奇性也已由权 $\chi$ 遮去。故两份近区都只需控制
$$
        \langle\theta(y)\Phi^1(0)\Phi^1(x)\rangle
                         -C(|x|)\chi(y)
                              \langle\theta(y)\Phi^1(0)\Phi^1(e_1)\rangle
$$
及把 $x$ 换成 $-x$ 的版本。在稍大的紧环上绝对值至多 $C d_\Phi r^{-3+\kappa-\nu}$，由[P39 的相对接触 (5)](../pulse/response.md#单磁接触的相对误差)。此处 $d_\Phi$ 是 P39 的包络，区别于 $d(s)$。

对每个 $N$，上式对 $x$ 的 $N$ 阶导数至多 $C_N d_\Phi r^{-K}$，**同一个** $K$ 可以用于全部 $N$。确实在欧氏时间轴选取方向使 $0,y$ 的时间差至少 $c r$，而另一腿离这两点的时间差都至少 $c$。可先对 $r$ 取小而固定的上限。给近对的板各留 $c' r$ 热隙，远腿留 $c'$ 热隙，谱锥使远腿的全部导数仅多付固定常数。用[相对板界 (3)](../pulse/response.md#从一张镜面到自由预测)和磁点的共同热隙上幂即得所求。由一维差分插值，对任意固定 $k$ 取 $N\gg k$ 得 $k$ 阶导数的可积上盖 $C_k d_\Phi r^{-3+(\kappa-\nu)/2}$。混合方向可极化。上述分割取相对于该腿的固定光滑截断。

远端 $|y|=R\gg1$，P39 的[远端误差 (6)](../pulse/response.md#远端的相对误差)为 $C d_\Phi R^{-4-\epsilon+\nu}$。任意阶 $x$ 导数粗界为 $C_N d_\Phi$，给三点共同固定热隙即可。参考项若有平移导数，同样用固定热隙，$\chi$ 可取导数有界的一维阶跃。两者插值仍有可积上盖。余下紧区用相对板界。故所求导数界成立，沿 P40 的子列还可在极限中逐阶求导，因为已有逐点极限和更高阶一致界。

归一尺度导数给
$$
   \left.\partial_t\right|_{0}\log C_{S_t\Phi_n}(e^x)
                      = f_n'(x)-f_n'(0) .
$$
$C$ 在紧环上有共同正下界及各阶导数界。由[固定时段的 P40 响应](../pulse/direction.md#整个固定时段的归一磁响应)及上段，右端除以 $c_n$ 后局部光滑趋于 $8\pi\lambda x$。积分可得
$$
       \frac{f_n(x)+(1+2\delta_n)x}{c_n}
                            \longrightarrow 4\pi\lambda x^2 .      \tag{3}
$$
在全实线上，左侧及其任意固定阶导数有上盖 $C_j(1+|x|)^2 e^{\nu|x|}$。事实上把局部界用在 $S_t\Phi_n$ 的 $|x-t|\le1$ 上，代价为 $C_j c_n e^{\nu|t|}$，先控 $f_n''$ 及更高阶，再积分两次。无相对归一时 $f_n'$ 及全部正阶导数由归一场的紧性一致有界。

## 从物理距离到预解参数

由 (3)，在 $r>0$ 的内紧集上有光滑收敛
$$
    \frac{C_n(r)-r^{-1-2\delta_n}}{c_n}
            \longrightarrow 4\pi\lambda r^{-1-2\delta}(\log r)^2
                    =\pi\lambda\partial_\delta^2 r^{-1-2\delta}.    \tag{4}
$$
左侧及任一阶对数导数可由
$$
      C_j(1+|\log r|)^2\max(r^\nu,r^{-\nu})
                           \max(r^{-1-2d_-},r^{-1-2d_+})
$$
上盖，其中 $0<d_-<\delta<d_+<1/4$ 可取[统一质量谱界 (1)](resolvent.md#质量标签支在零半径)中稍放宽的指数。用两个实指数之间的线段积分及正阶导数的绝对界即可。去掉有限项后有 $d_-<\delta_n<d_+$。

由[热二点式 (5)](scale.md#从物理热矩恢复两个函数)，
$$
          \frac{r C(r)}{2\pi}=\int e^{-mr}\,d\nu(E),
                \qquad m=2\sqrt E .
$$
确实取两段光向热隙的和各为 $r$，积分掉 $p$ 即得。对任意整数 $j\ge1$，
$$
     S_j(s)=\int_0^\infty \frac{r C(r)}{2\pi}\,
           \frac{(-\partial_s)^{j-1}}{(j-1)!}
                 \left(\frac{2\sin(2r\sqrt s)}{\sqrt s}\right)dr .  \tag{5}
$$
积分用光滑二进分割。先乘 $e^{-\epsilon r}$，右侧按质量谱积分正是
$\int (s+(m+\epsilon)^2/4)^{-j}\,d\nu(E)$，在正 $s$ 紧段光滑趋于左侧。另一方面，对 (4) 的差商代入右侧后，$r\to0$ 有可积上盖，因括号微分后为 $O(r^{2j-1})$。在 $r\sim R\ge1$，将正弦余弦拆成指数，对 $r/R$ 作任意多次分部。前述对数导数界对 $\epsilon\ge0$ 一致可用，故任意固定阶 $s$ 导数仍有任意快的二进尾。由此能交换极限。这一步保留了预解参数逐点的光滑收敛。

对纯幂 $C=r^{-1-2\delta}$，有
$$
            S_j(s)=b_j(\delta)s^{\delta-j},\qquad
            b_j(\delta)=\frac{\Gamma(j-\delta)}
                              {2\sqrt\pi\,\Gamma(1/2+\delta)(j-1)!}
$$
由[共形热核](relative.md#连接两种-laplace-核)。记 $F_{j,n}=s^{j-\delta_n} S_{j,n}$。则在内紧集光滑地
$$
  \frac{F_{j,n}-b_j(\delta_n)}{c_n}\longrightarrow
       \pi\lambda\big[b_j''(\delta)+2b_j'(\delta)\log s
                                    +b_j(\delta)(\log s)^2\big].    \tag{6}
$$
特别对 $d_{j,n}=j+\partial_{\log s}\log S_{j,n}$，有
$$
       \frac{d_{j,n}-\delta_n}{c_n}
               \longrightarrow 2\pi\lambda
                        \left(\log s+\frac{b_j'(\delta)}{b_j(\delta)}\right).
                                                                    \tag{7}
$$
$j=3$ 就是 $d_n$。这给 (1) 关于二点的部分。

## 首阶正平方消去及逐点转移

记 $F_n=F_{3,n},\ G_n=s^{3-\delta_n}t_{\Phi_n}$。有精确恒等式
$$
  \boxed{\qquad
        s^{3-\delta_n}\mathcal L_{\delta_n,n}
                     =\ddot F_n+G_n-2\dot G_n\ \ge0 .
        \qquad}                                                     \tag{8}
$$
确实将[质量预解平方的展开](resolvent.md#两个无量纲数)中的 $\alpha$ 取 $\delta_n-2$，代入 $q=S_3-s S_4-t_\Phi$，只含二点的项为
$(3-\delta_n)^2 S_3+(6\delta_n-21)sS_4+12s^2 S_5$，乘 $s^{3-\delta_n}$ 即 $\ddot F_n$。余项为 $(2\delta_n-5)t_\Phi-2\dot t_\Phi$，得到 (8)。

由[相对迹转移 (1)](relative.md#结论)，$G_n/c_n\to-2\pi\lambda b_3(\delta)$ 先在分布意义成立。由 (6)，$\ddot F_n/c_n\to 2\pi\lambda b_3(\delta)$ 光滑成立。故 (8) 除以 $c_n$ 后右侧趋于零分布，左侧非负，立即得到 (2) 第一行。再写成
$$
       \partial_{\log s}(s^{-1/2}G_n/c_n)
          =\frac{s^{-1/2}}2
                 (\ddot F_n-s^{3-\delta_n}\mathcal L_{\delta_n,n})/c_n .
$$
右侧局部按一阶范数收敛，左侧被微分的函数已有分布极限，故 $G_n/c_n$ 局部一致收敛，且其对数导数局部按一阶范数趋零。这给 $e_n=3G_n/F_n$ 的 (1)，也给 $\dot e_n/c_n\to0$ 的局部一阶范数收敛。

最后由 (7) 及 $b_3/b_2=(2-\delta)/2$ 得
$$
        \frac{d_n-d_{2,n}-e_n/3}{c_n}
                   \longrightarrow
                       2\pi\lambda\frac{1-\delta}{2-\delta}
$$
局部一致。因 $S_2^2/(S_1 S_3)\to 2(1-\delta)/(2-\delta)$，由[磁标签正交的下界 (4)](resolvent.md#两个无量纲数)即得 (2) 第二行。若仅有不可见迹方向或 $\lambda=0$，此下界给零。此页没有据此排除这种情形，也没有从任意固定紧段的首阶极限直接推出无限轨道的位移。

# 相邻基态跃迁在每个荷段的总平方下界

**条件定理，研究推导待复核。** 沿[高荷球态的小片估计](patch.md)和[实时间局部交换](excitation.md)的假设。写
$$
                h=\Delta,\qquad d_i=L_i-L_{i-1},\qquad
                f_i=\langle O_{i-1}(0)Z(e)\bar O_i(\infty)\rangle .
$$
则每个固定 $1\le A<B<\infty$，对充分大的 $k$，
$$
              \boxed{\qquad
                 \sum_{Ak<i\le Bk} f_i^2\ \ge\ c_{A,B} k^h .
              \qquad}                                              \tag{1}
$$
特别地，每段至少有一枚 $f_i\ge c_{A,B} k^{-(1-h)/2}$。更局部地，存在常数 $C,c>0$，使任意充分大的 $\mu$ 及 $1\le U\le c\mu$ 满足
$$
       \boxed{\quad
          \sum_{\substack{i\ge1\\
            |d_i-\mu|\le C U \log^2(2+\mu/U)}}f_i^2
                            \ge c U^{2h}.
         \quad}                                                    \tag{2}
$$
对数平方可改成任意固定的 $1+\epsilon$ 次方，常数可变。窗口按实际能差而非荷序号选取，不要求有 $d_i$ 的收敛速率。两式均未把段内存在性加强为逐项下界。

## 相离两片强制有低频质量

取 $\mu$ 使 $d_j\le\mu\le d_{j+1}$，令 $K=D-L_j-\mu(Q-j)\ge0$。在单位球面取两份弦距半径 $s=s_0/U$ 的球冠，中心距 $4s$，$s_0>0$ 充分小。设 $A_u^\pm$ 为其中第 $u$ 份的 $Z,\bar Z$ 面积平均，不乘 $s^h$。记
$$
       \nu_{uv}^\pm(dx)=
           (A_u^\pm\Omega_j,\,E_K(dx)A_v^\pm\Omega_j).
$$
由[真空乘积下界 (2)](patch.md)，
$$
          \int (d\nu_{12}^++d\nu_{21}^-)\ge c U^{2h}.
$$
另一方面
$$
              \int e^{-itx}d\nu_{12}^+
                    -\int e^{itx}d\nu_{21}^-=0
                                   \qquad(|t|\le c_1/U),           \tag{3}
$$
这是[相离球冠的强交换](excitation.md#等时磁迹和短时交换)。$K$ 的额外内部转角不改变支撑。

给 $0<\alpha<1$，可取奇函数 $p$，其时间 Fourier 逆变换支在 $[-c_1/2,c_1/2]$，且
$$
                      0\le 1-p(x)\le C e^{-c x^\alpha}
                                               \quad(x\ge0).
$$
具体取总半宽至多 $c_1/4$、第 $n$ 个半宽为 $a n^{-1/\alpha}$ 的对称均匀概率的无穷卷积，记为 $\psi$。其 Fourier 变换为相应的 sinc 乘积，前 $c|x|^\alpha$ 个因子模至多一半，故有上述衰减。令 $p$ 为 $|\widehat\psi|^2$ 从零到 $x$ 的积分再除以正半轴总积分。支撑结论由求导得到。以 $p(x/U)$ 测 (3) 可先乘一个趋于一的平滑因子，其时间逆变换是任意窄的紧支单位近似，确保仍在交换区间，再对有限测度用支配收敛。因 $p$ 为奇，得到
$$
                  \int p(x/U)\,(d\nu_{12}^++d\nu_{21}^-)=0 .
$$
故上一条下界中可插入非负权 $1-p(x/U)$。按谱 Cauchy 并用两冠转动等价，得到
$$
                  c U^{2h}\le
                        \sum_{\pm}\int (1-p(x/U))\,d\nu_{11}^\pm .
                                                                    \tag{4}
$$
这一步同时用两个符号。只知道一份等时磁迹很大，不直接给某个相邻基态的跃迁大小。

## 能差上的望远镜

令 $\beta=\alpha/(1-\alpha)$。选固定 $a_0>0$ 充分小，使
$$
      W(x)=\int_0^1 e^{-tx-a_0 t^{-\beta}}\,dt,\qquad
               1-p(x)\le C W(x),\quad W(x)\le C e^{-c' x^\alpha}
                                                  \quad(x\ge0).
$$
第二式的上界由指数最小值给出。下界在 $t$ 为 $(a_0/x)^{1/(\beta+1)}$ 的一到两倍上积分即可，再补有界的 $x$ 区间。

记第一个球冠上
$$
          R_i^\pm(t)=(A_1^\pm\Omega_i,
                            e^{-t(D-L_i)}A_1^\pm\Omega_i).
$$
对所有 $i\ge1,t>0$，
$$
                  |R_i^\pm(t)-R_{i-1}^\pm(t)|
                              \le f_i^2 e^{\mp d_i t}.             \tag{5}
$$
在[两层背景差 (3)](adjacent.md#四差荷交换)中，把高荷置于零和无穷远。内层时间零放符号 $\pm$ 的腿，外层时间 $t$ 放反号腿。两条交换后的转移各为三点，第一条在单位球面上为 $f_i$，第二条的柱定标给 $f_i e^{\mp d_i t}$。真实高荷单位逐点相消，再按两球冠平均即为 (5)。另外按所在荷的谱底及[小片矩](patch.md#小片二阶矩与角核)有
$$
       0\le R_i^+(t)\le C(U^{2h}+(1+i)^h)e^{-d_{i+1}t},
       \quad
       0\le R_i^-(t)\le C(U^{2h}+(1+i)^h)e^{d_i t}.
$$
这里 $i=0$ 时用 $d_0=-h$。后一对上界沿用 (2) 首行的角积分。

选整数 $0\le m<j<n$。在负号一路从 $j$ 向下望远镜到 $m$，正号一路向上到 $n$。按
$\int e^{-tx}d\nu_{11}^\pm=e^{\pm\mu t}R_j^\pm(t)$，
对 (4) 放大到 $C W(x/U)$，得到
$$
 \begin{aligned}
   c U^{2h}\le{}&
       \sum_{m<i\le n} f_i^2 W(|d_i-\mu|/U)\\
       &+C\big[U^{2h}+(1+m)^h\big] W((\mu-d_m)/U)\\
       &+C\big[U^{2h}+(1+n)^h\big] W((d_{n+1}-\mu)/U).
 \end{aligned}                                                      \tag{6}
$$
保留最后两项的整份角核上盖，避免按区间外所有 $f_i$ 求和。

## 选端点

由[大荷主项](../current/stereo.md)和凸性，$d_i/\sqrt i\to u_*=\frac32\lim L_i/i^{3/2}$，可在 $(1\pm\epsilon)i$ 处取割线再送 $\epsilon\downarrow0$。令 $m=\lfloor Ak\rfloor,n=\lfloor Bk\rfloor$，$\mu$ 为 $d_m,d_{n+1}$ 的中点。取 $U=\delta\sqrt k$，$\delta$ 固定充分小，则 (6) 的两个端项均至多为左侧四分之一，证明 (1)。

证明 (2) 时令 $D_0=C_0 U\log^{1/\alpha}(2+\mu/U)$。先选充分大 $C_0$，再把允许的 $U/\mu$ 上限取小，保证 $D_0\le\mu/2$。取 $m$ 为 $d_i<\mu-D_0$ 的最后指标，$n+1$ 为 $d_i>\mu+D_0$ 的首指标。它们均为 $O(\mu^2)$，而
$W(D_0/U)\le C(2+\mu/U)^{-c' C_0^\alpha}$。
从而端项也能吸收，区间内 $W$ 直接放到一即可。取 $\alpha=1/2$ 得所列版本。

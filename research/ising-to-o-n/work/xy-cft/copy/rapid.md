# 用一枚径向时间窗取得任意幂次的局部收缩逼近

**研究推导，待复核。** 本页加强[局部列算子](column.md)和[一次幂的有限带误差](rate.md)。只用一个紧支径向时间窗，保持真实局部性，在图投影上逐次获得任意阶径向正则性。以下不假定单枚实时间涂抹场本质自伴，也不要求磁空间等于完整物理空间。

## 结论

给一枚[实时间有限能标签场](covariant.md) $A=\phi_v(f)$，$v$ 为能量 $\le L$ 的单位球向量，$f$ 光滑紧支于物理双锥 $O$。允许先作任意固定的、在紧支撑上正则的共形搬动，或有限个此类场求和。记 $D$ 为完整物理径向能量。取 $\tau>0$ 充分小，沿 $e^{itD}$ 的运动对 $|t|\le\tau$ 仍在 $O$ 内。设
$$
     \chi(t)=
       \begin{cases}
            \exp(-1/(\tau^2-t^2)),& |t|<\tau,\\
            0,& |t|\ge\tau .
       \end{cases}
$$
从 $\mathscr D_D$ 出发取闭列
$$
       F=\overline{\,\xi\longmapsto
              \chi(t)e^{itD} A e^{-itD}\xi\,}
              :\ \mathcal K\to L^2(\mathbb R,dt;\mathcal K).
$$
取 $h\in C_c^\infty(-\tau,\tau)$，$\|h\|_2\le1$，$P_h$ 表时间槽取内积。$s>0$ 时令
$$
      R_s=(1+s^2 F^* F)^{-1},\qquad Z_{s,h}=P_h\,s F R_s.           \tag{1}
$$
它们为 $O$ 内的有界收缩，逐场强星连续。取遍这些收缩就生成**全部物理双锥代数**，不需对 (1) 再作模共轭。可以只取每个能带内的一组张成标签及可数个 $f,h,\tau,s$。

记 $X$ 为 (1) 中任意一个或其伴随。$X$ 保持 $\mathscr D_D$。对任意正整数 $l$ 有有限 $m_l$，存在同一列收缩 $X_N$，在每份不动场上均只作用在 $D\le 3N$ 的有限带，满足
$$
      \boxed{\qquad
           \|(X-X_N)\xi\|
                     \le C_l N^{-l}\|(1+D)^{m_l}\xi\|
                             \quad(\xi\in\mathscr D_D).
               \qquad}                                             \tag{2}
$$
近似本身无需保持局部性。每个 $X_N$ 只用同带上的[三点和群矩阵 (6)](column.md#只用有限能带内的三点矩阵)、有限积分及有限矩阵运算。所有常数对固定试验、标签带宽和窗口一致于不动场及单位球标签。后文还证明 $X$ 和 $X_N$ 及其伴随在**每一固定阶** $D$ 图范数下有共同界，于是可在固定有限乘积和酉指数中保留 (2)。

## 去掉左端酉

用 $\mathbb T=i\partial_t$ 表全轴时间频率，Fourier 变换取核 $e^{it\omega}$。令 $W\eta(t)=e^{itD}\eta(t)$。先对无左酉的列操作，
$$
                      \Gamma\xi=\chi\,\mathcal A\xi,\qquad
                       (\mathcal A\xi)(t)=A e^{-itD}\xi .
$$
按[图界 (2) 的未搬动版本](rate.md#时间轴上的参数)，有整数 $m$ 使
$$
 \|(1+D)^k A w\|+\|(1+D)^k A^\sharp w\|
                      \le C_k\|(1+D)^{k+m}w\|\qquad(k\ge0).        \tag{3}
$$
$A^\sharp$ 是形式伴随。尤其对任意 $\xi\in\mathcal K$，$\mathcal A\xi$ 是向量值温和分布，测试 $\varphi$ 时
$$
        \|(\mathcal A\xi)(\varphi)\|
          \le C\|\xi\|\sup_{\lambda\ge0}
                             (1+\lambda)^m|\widehat\varphi(-\lambda)|
          \le C'\|\xi\|\sum_{j=0}^m\|\partial^j\varphi\|_1 .
                                                                    \tag{4}
$$
先把 $\Gamma$ 定义在最大弱域，即 $\chi\mathcal A\xi$ 在 $L^2$ 中。它为稠密闭列。下面证明这确实就是 $\mathscr D_D$ 上的闭包。

对 $p\in C_c^\infty(\mathbb R)$，$N\ge2$，写 $p_N(x)=p(x/N)$，定义
$$
     C_N\xi=
           \Gamma p_N(D)\xi-p_N(\mathbb T)\Gamma\xi
              =[\chi,p_N(\mathbb T)]\mathcal A\xi .                 \tag{5}
$$
等式按分布成立，因为 $\mathcal A$ 恰交织两个频率。对 $s\ge0$ 写 $H^s_t=\operatorname{Dom}(1+|\mathbb T|)^s$。有
$$
 \boxed{\quad
       \|C_N\xi\|\le C_{s,\epsilon}N^{-1-s+\epsilon}
                        \big(\|\Gamma\xi\|_{H^s_t}+\|\xi\|\big)
          \quad(\epsilon>0).
        \quad}                                                       \tag{6}
$$
$s=0$ 时允许任意上述 $p$，$s>0$ 时要求 $p$ 的支撑离零有正距。常数只需 (3) 的 $k=0$ 界。特别，取 $p$ 在零附近等于一，$p_N(D)\xi$ 便在两槽同趋 $\xi,\Gamma\xi$，因而 $\mathscr V$ 已为 $\Gamma$ 的图核心，$F=W\Gamma$。


## 交换子的两份估计

记 $p_N(\mathbb T)$ 的核为 $NK(N(t-u))$，$K$ 是固定 Schwartz 函数。将核中的 $\chi(t)-\chi(u)$ 对 $t-u$ 在 $u$ 处展开到 $J-1$ 次。取 $J>m$。余项乘核后，对 $u$ 取 $\ell\le m$ 阶导数再取一阶范数，至多
$$
             C_{J,\ell}N^{\ell-J}
                    (1+\operatorname{dist}(t,[-\tau,\tau]))^{-2}.
$$
因为余项的 $a$ 阶 $u$ 导数至多 $C_J |t-u|^{J-a}$，各阶核快速衰减。$t$ 在支撑外时只有 $u$ 位于支撑内才有贡献。用 (4)，余量的 $L^2_t$ 范数至多 $C_J N^{m-J}\|\xi\|$。

各非零 Taylor 项是常数倍
$$
            N^{-j}p^{(j)}(\mathbb T/N)\big(\chi^{(j)}\mathcal A\xi\big),
                        \qquad 1\le j<J .
$$
给定任意大 $B$，有分解
$$
             \chi^{(j)}=b_{j,N}\chi+r_{j,N},
    \quad
       \|\partial^\ell b_{j,N}\|_\infty\le C_{B,j,\ell}(\log N)^{c_{j,\ell}},
    \quad
       \|r_{j,N}\|_{C^m}\le C_{B,j}N^{-B}.                          \tag{7}
$$
确实在距端点至少 $c/\log N$ 的内部取精确比值 $\chi^{(j)}/\chi$，在半距内平滑截到零。比值和各阶导数在内部只按距端点的负幂增长，剩余项在端点附近平坦到指数阶，取 $c$ 足够小即可。两函数均紧支在 $[-\tau,\tau]$。$r_{j,N}$ 项经 (4) 或对 $|\omega|\lesssim N$ 的 Fourier 变换估计，范数至多 $C N^{m+1-B}\|\xi\|$。$b_{j,N}$ 项的输入是 $b_{j,N}\Gamma\xi$，其 $H^s_t$ 范数至多 $(\log N)^{C_s}$ 的常数倍乘 $\|\Gamma\xi\|_{H^s_t}$，用 Fourier 卷积的带权一阶范数即可。$p$ 支撑离零时，输出二阶范数再得 $N^{-s}$。取 $J,B$ 足够大并将对数损失吸入 $N^\epsilon$，即得 (6)。

另有频率定位。若 $p$ 支在 $1/2\le |x|\le 2$，对任意 $l>0$，
$$
 \big\|\mathbf1_{\{|\mathbb T|\notin[N/4,4N]\}} C_N\xi\big\|
                           \le C_l N^{-l}\|\xi\| .                 \tag{8}
$$
因为 (5) 第二项在该区域为零，第一项的 Fourier 变换有上界
$$
             C(1+N)^m\|\xi\|\sup_{\lambda\in[N/2,2N]}
                                     |\widehat\chi(\omega-\lambda)| .
$$
这是 (4) 第一式在已经截带的向量上使用。$\widehat\chi$ 快速衰减，证毕。


## 图投影保持每一阶图

固定 (1) 的参数并吸收入 $A$。置 $\mathcal L=D\oplus\mathbb T$，记 $P$ 为 $\Gamma$ 的图投影，$z=Py=(u,\Gamma u)$。则对任意非负整数 $k$，
$$
          \|(1+|\mathcal L|)^k Py\|
                         \le C_k\|(1+|\mathcal L|)^k y\| .          \tag{9}
$$
选取实函数 $p$ 支在 $1/2\le|x|\le2$，在 $3/4\le|x|\le3/2$ 为一。令 $p_N=p(\cdot/N)$，此处专取二进 $N$。由 $z-y$ 正交于图，有
$$
 \begin{aligned}
       \|p_N(\mathcal L) z\|^2
          &=\langle p_N(\mathcal L)y,p_N(\mathcal L)z\rangle\\
          &\quad +\langle z-y,\,(0,-C_N^{[2]}u)\rangle ,
 \end{aligned}
$$
其中 $C_N^{[2]}$ 是 (5) 以 $p^2$ 代替 $p$ 的算子。确实从 $p_N(\mathcal L)^2z$ 中减去图向量 $(p_N(D)^2u,\Gamma p_N(D)^2u)$ 即可。

设已知指数 $s$ 的 (9)，起始 $s=0$。记 $\|y\|_s=\|(1+|\mathcal L|)^s y\|$。用 (8) 将第二行的 $z-y$ 也限到该频带，只损失任意逆幂。按 (6) 取 $\epsilon=1/4$，第二行的绝对值至多
$$
                            C_s N^{-2s-3/4}\|y\|_s^2 .
$$
于是
$$
       \|p_N(\mathcal L)z\|^2
          \le 2\|p_N(\mathcal L)y\|^2
                              + C_s N^{-2s-3/4}\|y\|_s^2 .
$$
乘 $N^{2s+1/2}$ 求和，二进带有界交叠并覆盖高频，即得 $s+1/4$ 阶的 (9)。迭代证明任意整数阶，常数只依赖 $m$ 及 $\|A(1+D)^{-m}\|$ 的上界和窗口。

把 (9) 的结论传回 (1)。对第一槽直接取 $y=(w,0)$。第二槽的读取为
$$
            P_h W\eta=\int\bar h(t)e^{itD}\eta(t)\,dt .
$$
它把 $H^k_t$ 连续送入 $\operatorname{Dom}(1+D)^k$，只须把每个 $D$ 移到 $h$ 和 $\eta$ 上作时间微分。反向 $W^*P_h^*$ 将 $\operatorname{Dom}(1+D)^k$ 连续送入 $H_t^k$，由固定紧支 $h$ 直接得出。因此 $R_s,Z_{s,h}$ 及其伴随都在每阶 $D$ 图范数中有一致上界。


## 有限带列

取 $Q_N=q_N(D)$，其中 $q_N$ 在 $[0,N]$ 为一，在 $[2N,\infty)$ 为零，$0\le q_N\le1$，连续。令
$$
           A_N=Q_N A Q_N,\qquad
           \Gamma_N w=\chi(t) A_N e^{-itD} w ,
$$
$P_N$ 为 $\Gamma_N$ 的正交图投影。所有 (3)、(9) 的常数对 $N$ 一致。(3) 及谱截断给
$$
       \|(A_N-A)w\|+\|(A_N^*-A^\sharp)w\|
                \le C_l N^{-l}\|(1+D)^{m+l}w\| .                  \tag{10}
$$
右输入截断用 $k=0$，左输出截断用 $k=l$。

取 $y=(w,W^*P_h^*w')$，允许任一分量为零，$w,w'$ 先在 $\mathscr D_D$ 中。写
$$
            Py=(u,\Gamma u),\qquad (1-P)y=(-\Gamma^*\nu,\nu).
$$
由 (9) 有 $\|(1+D)^j u\|\le C_j B_j$，$B_j=\|(1+D)^jw\|+\|(1+D)^jw'\|$。由 $\nu=y_2-\Gamma u$ 及 (3)，其**空间带**图范数也有
$$
               \|(1\otimes (1+D)^j)\nu\|_{L^2_t}
                                                 \le C_j B_{j+m}.
$$
所以 $\Gamma^*\nu$ 可以按 $\int e^{itD} A^\sharp\chi(t)\nu(t)\,dt$ 直接计算，先同核心向量配对，再用绝对可积性。由 (10)，
$$
 \begin{aligned}
   \|(1-P_N)P y\|&\le \|(\Gamma_N-\Gamma)u\|
                                      \le C_l N^{-l} B_{m+l},\\
   \|P_N(1-P)y\|&\le \|(\Gamma_N^*-\Gamma^*)\nu\|
                                      \le C_l N^{-l} B_{2m+l}.
 \end{aligned}
$$
前一式以图向量 $(u,\Gamma_N u)$ 比较，后一式以图的垂直向量 $(-\Gamma_N^*\nu,\nu)$ 比较。因此 $(P_N-P)y$ 同样有逆幂上界。对 $P_N$ 取同一两块及其伴随便得 (2)，可取 $m_l=2m+l$。第一块在 $D>2N$ 上是恒等，可左右另乘 $q'_N(D)$，该函数在 $[0,2N]$ 为一，$[3N,\infty)$ 为零。只增加 (2) 允许的误差，并保持每阶图范数上界。

显式地，有限矩阵中令
$$
   \begin{aligned}
       C_N&=\int\chi(t)^2 e^{itD}A_N^*A_N e^{-itD}\,dt,\\
       B_{N,h}&=\int\bar h(t)\chi(t)e^{itD}A_Ne^{-itD}\,dt .
   \end{aligned}
$$
此处 $C_N$ 只在本式表示 Gram 矩阵。原 $s$ 已吸收，输出即 $(1+C_N)^{-1}$ 与 $B_{N,h}(1+C_N)^{-1}$。用[紧转动搬回原点 (6)](column.md#只用有限能带内的三点矩阵)计算 $A_N$，只需小于等于 $3N$ 的有限带及输入标签带。对固定 $N$，这些压缩和矩阵函数由[跨场三点矩阵传递 (2)](continuous.md#结论)和光滑截断，在任一离端的稍大带上有正确极限。由 (2) 先在一份固定有限带的向量上令 $N$ 增大，再用 [完整物理带稠密](physical.md#结论)及收缩性得整个物理空间的强星收敛。

对任何固定有限表的乘积逐项替换。每个右输入所需的 $D$ 图范数都由 (9) 后的共同界控制。取固定有界自伴组合的酉指数时，在每个所需的图范数中指数级数按算子范数收敛且有共同上界，再用[一次 Duhamel 比较](rate.md#进入有限词前作一次平滑)即可。故 (2) 保留在这些操作下，特别在任一固定有限辅助矩阵上的所有真空输出都可按任意逆幂的精度计算。


## 局部性及恢复原场

对 $O$ 的对易代数中任意 $Y$ 作趋于零宽度的径向时间平均 $Y_\delta$。它保持 $\mathscr D_D$。对足够小的宽度以及 $\chi$ 支撑内的所有 $t$，$Y_\delta$ 同 $e^{itD}A e^{-itD}$ 在 $\mathscr D_D$ 上对易，因为原窗的整个运动轨迹紧含于 $O$，各运动后的场仍隶属 $O$ 的物理代数。按 (5)–(6) 给出的图核心先延至 $\operatorname{Dom}F$，再对 $Y_\delta$ 取强极限。$Y^*$ 同理。由此 $F$ 与 $Y$ 交织，$F^*$ 同样交织，故 (1) 均为局部收缩。

反向，记上述生成元的冯诺伊曼代数为 $N$，取 $Y\in N'$。对 $Y$ 仍作小径向时间平均，令 $A$ 为任意一个严格内支撑的指定窗。先把 $\tau$ 取得足够小，给支撑运动另留余量。对 $|u|$ 充分小，
$$
      e^{-iuD} R_s(A)e^{iuD}= R_s(e^{-iuD}A e^{iuD}),\quad
      e^{-iuD} Z_{s,h}(A)e^{iuD}=Z_{s,h}(e^{-iuD}A e^{iuD}).
$$
这是同一时间轴群对易及相同的图核心给出的。右端属于 $N$，因[完整场协变](covariant.md#逐点缩小和后裔)把搬动后的 $A$ 写成仍在内支撑的有限个涂抹场之和。因此足够小的 $Y_\delta$ 同 $Z_{s,h}(A)$ 对易。对 $\xi\in\mathscr D_D$，先取 $s\downarrow0$，用
$$
             s^{-1}Z_{s,h}\xi\longrightarrow P_h F\xi
$$
并对 $Y_\delta\xi$ 作同样操作，再用趋于时间零的平均 $h$，允许作线性倍乘。由于两份输入在 $\mathscr D_D$ 中，被积向量连续且 $\chi(0)>0$，于是 $Y_\delta A\xi= A Y_\delta\xi$。按原公共核心传到 $A$ 的闭图，再令 $\delta\downarrow0$。对 $Y^*$ 相同，说明 $A$ 的闭包隶属 $N$。由[有限组原场的局部生成](covariant.md#共同域和局部代数)，$N$ 即所求全部物理代数。

最后，只使用各带一组基时，先允许有理复系数及有理有限和。由于 (2) 的所有估计在固定紧内窗表的收敛列上共用，有限矩阵计算给出这类同场输入的强星连续性。可从任何逐带稠密张成表及光滑窗的稠密可数表恢复上述闭包，并可把 $\tau,s$ 限为正有理数。更小的 $\tau$ 已足以完成上一段论证。

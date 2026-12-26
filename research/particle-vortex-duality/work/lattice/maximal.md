# 大正质量下的多单极与真实磁通

**研究推导，待复核。** 采用[真实点插入 (2)](../current/unique.md#结论)和[平台 (2)](plateau.md#结论)的定标。先取齐次原 GG 的热力学及连续极限，再令实质量平方增量 $t=m^2\to\infty$。每份 $t$ 可独立取压强可微点的律或左右任一单侧。$e>0$ 是固定物理电荷，$c_e=e/(2\pi)$。所有光滑测试取固定物理支撑，允许穿过磁荷及彼此重叠。

## 结论

令 $q=\sum_i d_i\delta_{x_i}$ 为中性表，$1\le|d_i|\le8$，$x_i$ 两两互异。记
$$
 \begin{aligned}
      G(x)&=1/(4\pi|x|),& u_q&=-\nabla Gq,&
      p_d&=\Delta_d,& \sigma&=\sum_i p_{d_i},\\
      c_d&=\exp\big[p_d(\gamma_{\rm E}-\log2)/2\big],\qquad&
      D(q)&=\exp\left[-\frac1{c_e^2}
                            \sum_{i<j}d_i d_j G(x_i-x_j)\right].
 \end{aligned}
$$
则
$$
 \boxed{\begin{aligned}
 m^{-\sigma}\mathcal M_{\boldsymbol d,t}(\boldsymbol x;f/m,h)
       &\ \longrightarrow\ D(q)\left(\prod_i c_{d_i}\right)\\
       &\quad\cdot\exp\left[-\frac e{2\pi}\int f
                         +i(u_q,h)-\frac{c_e^2}2(h,P_T h)\right].
 \end{aligned}}                                                     \tag{1}
$$

在互离紧集、固定组测试的复系数紧集上一致，含全部源导数。各阶混合矩还在上述位置上以所有固定阶位置导数收敛。因此真实带荷概率下
$$
        (T_t/m,J_t)\ \Longrightarrow\
               \big(-e/(2\pi),\,u_q+c_e P_T W\big)
$$
在任意有限组测试上成立，$W$ 是三分量标准实白噪声，$P_T$ 为横向投影。$T_t$ 用零增量共同中心，只读均值的首阶，未给去均值后的主涨落。右侧保留点间 Coulomb 作用以及带源的确定纵向场。沿梯度 $h=d\xi$ 的读数恰为 $-\sum_i d_i\xi(x_i)$。

进一步，对每个 $t$ 先在物理空间作任意紧支光滑实质量平方改变 $v_t$，用改后真空重新作分母。若
$$
                            \|v_t\|_\infty=o(t),                     \tag{2}
$$
则 (1) 对改权后仍成立，含全部源导数。这里不要求支撑的直径或测试导数有共同上界，只对被读出的 $f,h$ 用固定组窗。在这份推广中不主张位置导数收敛。

## 先对位置积分

在[角场联合概率 (1)](phase.md#结论)中置 $\widetilde V_{d,m}=m^{-p_d}V_{d,t}$。按分离位置上的分布恒等式，
$$
 \begin{aligned}
 m^{-\sigma}\mathcal M_{\boldsymbol d,t}(\boldsymbol x;f/m,h)
 &=D(q)e^{i(u_q,h)-c_e^2(h,P_T h)/2}\\
 &\quad\cdot
 E\left[e^{T_t(f)/m+B_t(h)}
                  \prod_i\widetilde V_{d_i,m}(x_i)\right].
 \end{aligned}                                                       \tag{3}
$$

对固定实窗 $f$，由[压强界 (1)](../gauge/thermal.md#结论)和[大质量热均值 (1)](../gauge/asymptotic.md#结论)，
$$
 \frac{q_t}m\int f\ \le\
    \log E e^{T_t(f)/m}
       \ \le\ \int [P(t-2ef(x)/m)-P(t)]\,dx
                \ \longrightarrow\ -\frac e{2\pi}\int f .
$$
$q_t$ 在此表示热均值密度，区间内的全部压强斜率均为 $m/(4\pi)+o(m)$。两端同极限，误差在共同支撑与上确界有界时一致。故 $T_t(f)/m$ 趋确定值。由[横向场二次界](reflection.md#统一的相位误差)，$B_t(h)$ 对各固定实窗在均方趋零，且次高斯界与质量无关。这些结论允许任意固定实倍及全部有限阶矩。

由[平台的共同角 (4)](plateau.md#结论)，固定测试下 $\widetilde V_{d,m}$ 趋于 $c_d e^{id\alpha}$ 乘 Lebesgue 测度，含全部联合矩。其各固定阶矩对固定支撑、上确界有界的测试有共同上界。因而 (3) 在对各点作积测试后收敛到 (1)，并有[积分界 (1)](atlas.md#输入与结论)。说明乘确定系数的细节。先在紧支互离积盒的稍大邻域上乘切口，将 $D(q)e^{i(u_q,h)}$ 展成联合 Fourier 级数。系数绝对可和，因 $u_q$ 与光滑测试配对后在各点位置光滑。每项调制不改上确界，故用 Hölder 上界乘系数求和即可。对固定有限组源取复紧集，以上界仍成立，且可按 Cauchy 取各阶源导数。


## 从积分到点

各单极乘实系数 $m^{-p_d}$，不改变[真实反射正性](../current/puncture.md#结论)和[两镜谱锥](light.md#结论)。中性读数 $T_t/m,J_t$ 的多项式及指数具有所需的开侧词表示。指数可先展开，多项式及有限幅度源的反射配对由固定 $m$ 的[实指数界](../current/puncture.md#实源的一致界)取极限。反射后的点数可以增加，但每个点的绝对荷数仍不超过八，镜面空带保持正互距，故上节的积分界也适用于每个需要的端点平方。

用[整组平移](atlas.md#输入与结论)，得各阶混合矩连同各固定阶位置导数在互离紧集上一致收敛。为取任意复源，先对每个小盒支撑的一个实指数用同一页的局部版，得到逐点一致上界。这里实指数指 $e^{T_t(f)/m+J_t(w)}$，$f,w$ 均实。给定互离点号紧集以及源的支撑盒，用有限分割将一般实指数的指数部写成 $L$ 个小盒上实读数 $Y_\ell$ 之和。记 $d\nu_{m,q}$ 为已乘 $m^{-\sigma}$ 的真实带荷有限正测度。则
$$
              \int e^{\sum_\ell Y_\ell}d\nu_{m,q}
                \ \le\ \prod_{\ell=1}^L
                       \left(\int e^{L Y_\ell}d\nu_{m,q}\right)^{1/L}
                \le C .
$$
对每个小盒只发生固定倍的实幅度改变。因此整函数在复紧集上一致有界。用零源处的各阶系数收敛和正常族即得 (1)，可沿任意收敛的移动点列检验。

## 真实质量改动


以 $[v]$ 标识先将基线改为 $t+v$，并以相应真空作分母。对 $f=0,h=-iw$，$w$ 实，按[带实磁通倾斜的质量序 (5)](../current/unique.md#真实磁通倾斜的质量序)，
$$
     \mathcal M_{\boldsymbol d,t_-}(\boldsymbol x;0,-iw)
          \le \mathcal M_{\boldsymbol d,t}^{[v_t]}(\boldsymbol x;0,-iw)
          \le \mathcal M_{\boldsymbol d,t_+}(\boldsymbol x;0,-iw)
$$
只需左右取可微点 $t_-<t-\|v_t\|_\infty$ 及 $t_+>t+\|v_t\|_\infty$。对每个固定 $t$ 在原格上比较，传至连续律，逐点定标与确定 Coulomb 项相同。按 (2) 可取 $t_\pm/t\to1$。两边乘 $m^{-\sigma}$ 后由 (1) 均趋相同值。

最后加入 $f$ 实，即再将 $v_t$ 改为 $v_t-2ef/m$，并补乘
$$
         \frac{E_t\exp[T_t(-v_t/(2e)+f/m)]}
                    {E_t\exp[T_t(-v_t/(2e))]} .
$$
取对数，沿 $f/m$ 的实线段积分。段上真空的热均值对非负窗按[逐站半径序](../gauge/thermal.md#逐点单调的联合源)夹在稍扩大的 $t_-,t_+$ 两端。分开 $f$ 的正负部，用热均值首项，得该对数趋 $-e\int f/(2\pi)$。这一步未将扩大支撑乘上误差。实轴夹逼在实幅度紧段提供共同上界，由正测度即得复紧集上界。逐变量唯一性及 Cauchy 公式给结论。

# 从齐次真单极的纯点核恢复真实磁通及其接触项

**研究推导，待复核。** 固定[齐次 GG 的点律](../current/unique.md#结论)，实质量平方增量 $t$ 为任意压强可微点或单侧，采用[整数点核的联合旋转](../radial/rotation.md#结论)。取 $e>0$，$c_e=e/(2\pi)$，$J=*F/(2\pi)$ 是单位磁通。记真实点单极为 $\mathsf m_d(x)$，其点间 Coulomb 因子始终保留。真空分母下的期望记 $[\cdot]$，允许实或复线性指数 $e^{T(a)+J(w)}$，$a,w$ 均光滑紧支。特别
$$
      [\mathsf m(q)e^{T(a)+J(w)}]
            =\mathcal M_{\boldsymbol d,t}(\boldsymbol y;a,-iw),
       \qquad q=\sum_i b_i\delta_{y_i},\quad
       \mathsf m(q)=\prod_i\mathsf m_{b_i}(y_i).
$$

## 结论

令 $S_d(z)=[\mathsf m_d(z)\mathsf m_{-d}(0)]$，$1\le|d|\le8$。用[反荷点对的测试](undress.md#结论)，$x_\pm=x\pm hv/2$，$\int\psi v_i v_j=\delta_{ij}$。对实一形式 $f$ 定义点对的读法
$$
    \mathscr D_{d,h}(f)
      =\frac{c_e^2}{d h}\iint f(x)\cdot v\,\psi(v)
           \frac{\mathsf m_d(x_+)\mathsf m_{-d}(x_-)}{S_d(hv)}
                                                      \,dx\,dv .     \tag{1}
$$
它只在给定积分核中按分离点解释，不是已在概率上定义的真单极随机场。


若 $f$ 的支撑和其余各点号有正距，且 $1\le |b_i|\le8$，则
$$
 \boxed{\begin{aligned}
   \lim_{h\downarrow0}
      [\mathscr D_{d,h}(f)\,\mathsf m(q)e^{T(a)+J(w)}]
    &=[(J(f)-c_e^2(f,w))\mathsf m(q)e^{T(a)+J(w)}].
 \end{aligned}}                                                      \tag{2}
$$
其他荷点 $\boldsymbol y$ 的极限先按任意互离小盒内的测试读取，得到连续的极限核后再取点值。也可不放任何点号。$\mathscr D$ 中 $\psi$ 径向，故等价于在分子中用两种相反荷序的差除以二。没有要求 $w$ 或 $a$ 避开 (1) 的支撑、已有点号或彼此分开。收敛含这些源的任意阶混合导数。

由此，**只给分离纯单位点核的所有阶，就唯一确定真实磁通和任意整数点的联合律**，包括源交叠和穿点接触。$e$ 由同一份点核确定。结论针对每个给定物理处方，证明还给出有次序的提取公式。它与[磁通生成零荷反射空间](../radial/rotation.md#结论)的方向相反，且不以该空间等式为假设。

## 线性项与符号

记 $\Pi=P_T$，$P_L=1-\Pi$，$\mathcal E(q)=c_e^{-2}\sum_{i<j}b_i b_j G(y_i-y_j)$，$u_q=-\nabla Gq$。由[正角联合律 (1)](phase.md#结论)，
$$
   [\mathsf m(q)e^{T(a)+J(w)}]
     = D(q,w)\,
           E\left[e^{T(a)-iB(w)}
                               \prod_i V_{b_i}(y_i)\right],
$$

其中
$$
      D(q,w)=\exp\{-\mathcal E(q)+(u_q,w)
                            +c_e^2(w,\Pi w)/2\}.
$$
非中性两边恒零。加入 (1) 的偶极 $r=d(\delta_{x_+}-\delta_{x_-})$，分母恰好抵消偶极自己的确定因子及角二点。设 $\widehat W_h$ 为[实际角二点归一](undress.md#用实际二点归一)的角积。于是相对于右侧，角积内部增加 $\widehat W_h$，前面的确定系数再乘
$$
 \begin{aligned}
   \exp[-c_e^{-2}(r,Gq)+(u_r,w)]
      &=1+hd\,v\cdot\big(c_e^{-2}u_q(x)-P_L w(x)\big)
                                                   +O(h^2).
 \end{aligned}                                                       \tag{3}
$$
第二项的号来自 $(u_r,w)=(r,G\operatorname{div} w)$ 和
$\nabla G\operatorname{div}=-P_L$。展开在给定互离支撑上的任意有限阶光滑范数成立，源参数可在复紧集内。

因 $\widehat W_h(x,-v)=\overline{\widehat W_h(x,v)}$，(3) 的常数项贡献由[横向场恢复 (1)](undress.md#结论)正好是角期望内插入 $-iB(f)$。线性项由[偶极的弱平均 (6)](undress.md#固定半径撤去相位)得到确定数
$$
                           (u_q,f)-c_e^2(f,P_L w).
$$
其余为 $o(1)$。而左侧真实插入 $J(f)$ 对应的正是
$$
            (u_q,f)+c_e^2(f,\Pi w)-iB(f).
$$
故 (2) 的接触差是 $-c_e^2(f,w)$，在全部分量上，不能只取横向投影。


这些代入可在所有 $y_i$ 作互离积测试后证明。确定光滑系数在各变量上作 Fourier 级数，其导数界保证所需的绝对可和性。各角窗的调制不改变上确界，固定阶矩由角矩正核给出，高次实指数矩用角空间中 $B,T$ 的边缘界和 Hölder。与唯一的一份除以 $h$ 的奇偶极配对时，对它只用[二阶均值收敛及固定阶半范数界](undress.md#固定半径撤去相位)，其余乘积有足够高矩。若需在角测试变量 $x$ 也分解，可在常数项先对 $\boldsymbol y$ 展开，保留 $f$ 的固定阶导数。这样还能对所有附加源在复紧集用正常族或 Cauchy 公式。

## 按磁通个数归纳

给定纯单位点核，先只保留单位正负荷。取 $d=1$。由[点核的短距式](../current/unique.md#直接推论)及 $R_t$ 的抵消连续性，任一单位向量 $n$ 都给
$$
                \lim_{h\downarrow0} h\log S_1(hn)=\pi/e^2.
$$
所以读出 $e$ 甚至不依赖单位荷的整体正乘子。设已知含至多 $k$ 份磁通的一切分离点核，磁通测试可任意交叠。把 $a=0$，在 (2) 对 $w$ 的 $k$ 份实方向 $h_1,\ldots,h_k$ 求导并置零。则
$$
 \begin{aligned}
  [\mathsf m(q)J(f)\prod_l J(h_l)]
    &=\lim_{h\downarrow0}[\mathscr D_{1,h}(f)\mathsf m(q)
                                                   \prod_l J(h_l)]\\
    &\quad+c_e^2\sum_l(f,h_l)
                            [\mathsf m(q)\prod_{i\ne l}J(h_i)].
 \end{aligned}                                                       \tag{4}
$$

右侧在每个充分小但固定的 $h$ 上已经可读，包括 $\mathscr D$ 与外部点组成的真实点表。先按小盒测试取极限，再用[逐点连续性](../current/unique.md#结论)恢复所有 $\boldsymbol y$。最后允许 $f$ 穿过任意荷点。将 $f$ 在各荷点半径 $\epsilon$ 的邻域内乘光滑挖孔，切口幅度至多一。删掉的部分 $g$ 满足
$$
         |(u_q,g)|\le C_q \epsilon,\qquad
    \left\|J(g)-(u_q,g)\right\|_{L^s(\mathbb P_{t,q})}
                 \le C_{q,s}\|g\|_2=O(\epsilon^{3/2}),
$$
见[补偿磁通界](../guard/compensate.md#记号和结论)。在其余固定测试旁用 Hölder 即可。因此 (4) 的右侧始终先在小孔外读取，最后才送孔径趋零。没有在真实点碰撞上取发散的积分。

归纳给全部固定阶，复源按[实指数界](../current/puncture.md#实源的一致界)求和。其余整数荷可先用互异位置的同号单位荷，再取[消去组内确定因子的合并极限](../current/unique.md#直接推论)。真实点乘子须按原来的 $b[d],\Delta_d$ 及单位荷定标选取。这样由同一份单位点数据即得所有磁通与整数点核。在任何支撑、标签及质量都固定的比较中，若已给出带一个外加热源 $a$ 的整套纯点核和相应真空值，恢复磁通也只需同一 $a$ 下的计算，分母 $S_1$ 仍取无热源值。

这个归纳没有证明红外极限中点裂与送观察尺度可交换。特别，固定物理 $h$ 的 $h/L\downarrow0$ 与先送 $h\downarrow0$ 再送 $L\to\infty$ 是不同检验。

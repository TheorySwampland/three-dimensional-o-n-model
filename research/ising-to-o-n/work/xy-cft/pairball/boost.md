# 由局域推进荷识别光面测度

**条件推导，待复核。** 取[光面应力切向分量](null.md)的条件 W、H、单盒检验 (P)，亦可取 W 与正场检验 U。仍用 $H=P_u,\ p=P_v$，$K$ 为使 $(u,v)$ 变为 $(e^t u,e^{-t}v)$ 的推进生成元，$V_t=e^{itK}$。记 $A$ 为右楔 $W$ 的光滑局域制备，$B$ 为左楔 $W'$ 的光滑局域制备。这里可取实紧支 Gevrey 磁窗指数的有限乘积及其有限线性组合，在庞加莱群上作光滑紧支平均，全部支撑留在相应楔的内紧集。两侧制备作用于真空的复张成各自稠密。

取 $\beta\in C_c^\infty(\mathbb R)$ 实偶、在零附近恒一。则对每个实 $h\in C_c^\infty(\mathbb R)$，
$$
 \boxed{\quad
 \langle B\Omega,P_h A\Omega\rangle =
    \lim_{L\to\infty}\int \beta(v/L)h(y)
        \langle B\Omega,T_{vv}(0,v,y) A\Omega\rangle\,dv\,dy .
 \quad}                                                            \tag{1}
$$
$p$ 光滑的上述制备在 $p$ 图范数也稠密，可先作沿 $v$ 半轴的平移平均，再令核趋于单位。由于 $|P_h|\le \|h\|_\infty p$，(1) 唯一决定该算子在 $\operatorname{Dom}p$ 上的矩阵元。本页先给相反楔制备之间的极限，未宣称应力积分在整幅谱带上有一致算子界。

## 局域推进荷

置
$$
        J_\mu=x T_{\mu0}+t T_{\mu1}
               =u T_{\mu u}-v T_{\mu v},\qquad
        \partial_u J_v+\partial_v J_u-\tfrac12\partial_y J_y=0 .
$$
在[局域平移荷 (1)](../pairsector/charge.md#两个独立的欧氏时间面)中，把 $T_{0\mu}$ 换成 $J_0$，局域刚性作用就是 $K$。说明这个替换。用欧氏刚性速度 $w=(x,-\tau,0)$，反对称梯度与对称应力的收缩为零。故该页的两个时间面及侧项证明原样适用，欧氏通量用 $w_\mu T^E_{\nu\mu}$。延至 $\tau=-it$ 时零分量是 $-J_0$，活动磁点的欧氏刚性作用变为 $i(x\partial_t+t\partial_x)$。在零时刻以外可先平移中心，补上所需常平移。于是局部荷与磁场的交换子乘 $i$ 确实给推进导数。这里欧氏侧使用[全刚性运动的 Ward 式](../separated/sensor-ward.md#一般速度与接触)。

记 $\mathscr K$ 为在该局域等式允许的截断下积分的荷，时间权积分一。则
$$
                 [\mathscr K,A]\Omega=K A\Omega .                  \tag{2}
$$
先对磁多项式用乘法法则。指数乘积可按[联合整向量](../modular/local.md#联合整向量)在所有能量图范数下对真空及有限能量向量取 Taylor 极限。对于荷在最右的项，可在有限能量左槽上展开指数乘积的伴随。对推进导数则逐词对一枚测试作一次微分，仍为同样 Gevrey 界，仅多项数的一次因子，故可求和。再作群平均得 (2)。平均保证制备及伴随保持 $\operatorname{Dom}(1+H)^a(1+p)^b$ 各固定非负幂图域，因为与两种平移的迭代交换子有界，整数幂后取插值即可。

局部荷亦可取在倾斜时间 $\sigma=u+\alpha v$ 上，$\alpha>0$。对于光滑紧支实核 $g$、$\int g=1$，用
$$
                 \int g(\sigma)(J_v+\alpha J_u)\,du\,dv\,dy
$$
并加在相关因果支撑上为一的空间截断。这一替换在 (2) 中成立，因为两份积分都是守恒流与一个时间阶跃函数的梯度配对，阶跃在时间两端分别为零和一。两阶跃的差在制备的因果支撑上只有紧支撑，因两个时间方向都严格类时。对交换子先乘包含这部分的紧截断再用守恒即可。在 $t=(u+v)/2$ 的情形，$dt\,dx=du\,dv/2$，这也核对了因子。对平移荷作同样处理。

## 真空侧的估计

以下把 $T$ 作用于真空，一律允许用 $(1+H)^{-1/2}$ 降低能量要求。按[应力二点分解](../separated/curl.md#精确伸缩的情形)及[切向谱 (2)](null.md#真空向量与截锥)，各槽的谱范数以测度 $dp\,dk\,dm/p$ 读取，$\ell=(m^2+k^2)/(4p)$。分量 $T_{vv},T_{uv},T_{uu}$ 分别由乘子 $C p^2,Cp\ell,C\ell^2$ 上盖。具体地，二点的无迹部分可用
$$
       \frac{B_{\rm TT}}{48}\left(
           \frac{P_{ik}P_{jl}+P_{il}P_{jk}}2-\frac{P_{ij}P_{kl}}2
                        \right)|x|^{-2},
          \qquad P_{ij}=\partial_i\partial_j-\delta_{ij}\nabla^2
$$
表示。两端守恒无迹且齐次，系数由四槽同零向量比较给出。延拓后 $P_{uv}$ 的符号多项式绝对值至多 $p\ell$，即可得所述上盖。另有 $T_{yv},T_{yu},T_{yy}$ 分别用 $C p\sqrt{p\ell},C\ell\sqrt{p\ell},C p\ell$，因 $k^2,m^2\le4p\ell$。

取 $\rho$ 为两变量光滑紧支函数，允许在固定支撑上各阶导数有共同上界。以下两类真空向量施 $(1+H)^{-1/2}$ 后范数一致有界，且 $L\to\infty$ 时弱趋于零。
$$
 \begin{aligned}
  &\int L\rho(v/L,y/\sqrt L)\,T_{vv}(0,v,y)\Omega\,dv\,dy ,\\
  &\int L^{-1}\rho(v/L,y/\sqrt L)\,
       \mathbf1_{u>0}\chi(u)\big(u T_{uu}-vT_{uv}\big)(u,v,y)
                                  \Omega\,du\,dv\,dy .             \tag{3}
 \end{aligned}
$$
$\chi$ 光滑紧支。第一行以该负阶图范数定义，第二行的阶跃也可在 $u>0$ 内平滑逼近。确实用
$$
                p'=Lp,\quad k'=\sqrt L k,\quad m'=\sqrt L m,
                          \qquad \ell'=\ell .
$$
谱测度的因子是 $L^{-1}$。两行的涂抹 Fourier 变换乘上分量上界后均不超过 $C_N L^{1/2}(1+p'+|k'|)^{-N}$。第二行用 $\mathbf1_{u>0}\chi(u)$ 及其乘 $u$ 的变换分别为 $O((1+\ell)^{-1})$ 和 $O((1+\ell)^{-2})$，对固定阶跃轮廓按趋零宽度平滑时一致成立。最后
$$
           \int_0^\infty\frac{dm'}{1+\ell}
                  \le C\sqrt{p'}
$$
足以积分。频率 $p$ 集中至零，向量本身在 $p>0$，故弱趋于零。固定 $L$ 时也可用这些上盖对 $u=0$ 的近似恒等及阶跃逼近取极限。

另一个常用估计是
$$
     \left\|(1+H)^{-1/2}
           \int \rho(v/L,y) T_{vv}(0,v,y)\Omega\,dv\,dy\right\|
                     \lesssim L^{-5/4}.                            \tag{4}
$$
这次 Fourier 变换及分量上界为 $C_N L^{-1}(1+p'+|k'|/\sqrt L)^{-N}$，对 $k'$ 积分多付 $\sqrt L$。该估计亦在上述有界测试族上一致。

## 把局域荷移至光面

令 $\mathcal D_0$ 取自[光面切向分量](null.md#横向积分的能量改进)，即图范数平方为
$\|(1+p)^{7/2}\xi\|^2+\|H^{1/2}(1+p)^3\xi\|^2$。取任意 $C\in M(W)'$ 满足 $C\Omega,C^*\Omega\in\mathcal D_0$。下面在一侧只要求这些条件，另一侧仍取局域光滑 $A$。令 $\gamma$ 为在零附近为一的实偶光滑紧支函数，平台取得充分宽，记形式
$$
           K_L=-\int v\beta(v/L)\gamma(y/\sqrt L)
                             T_{vv}(0,v,y)\,dv\,dy .
$$
有
$$
             \lim_{L\to\infty}\langle C\Omega,K_L A\Omega\rangle
                             =\langle C\Omega,K A\Omega\rangle .     \tag{5}
$$

考察分布 $\mathfrak J_\mu=\langle C\Omega,[J_\mu,A]\Omega\rangle$，支在 $A$ 的因果支撑内，守恒。制备支撑在 $a\le u\le b,\ -b\le v\le-a$ 及 $|y|\le b$ 内，$a>0$。取充分小的 $\alpha>0$，使 $\sigma=u+\alpha v$ 在制备上大于 $3a/4$。取光滑 $\lambda$，在 $\sigma\le a/4$ 为一，在 $\sigma\ge a/2$ 为零。再取紧支 $\chi$，在 $[0,b+1]$ 上恒一。对守恒式用测试
$$
          \mathbf1_{u>0}\chi(u)\lambda(\sigma)
                         \beta(v/L)\gamma(y/\sqrt L) .
$$
阶跃先在正侧平滑。各导数项只有以下几类。

* $\lambda'$ 项在固定紧因果截面内，其上 $u>0$，其余截断为一。由 (2) 该项恰为 $-\langle C\Omega,K A\Omega\rangle$。
* 在其余项的相关因果支撑上，$0\le u\le b,\ v\le-a$，且 $|y|\le b+\sqrt{b(b+|v|)}$。故 $\chi'$ 和 $\gamma'$ 不贡献。$\beta'$ 项在 $v$ 为负且 $|v|$ 与 $L$ 可比处，$\lambda=1$。其应力支撑在 $W$，可由[同域从属](../pairsector/affiliation.md)把 $C$ 移到应力另一侧。具体地，实涂抹 $T(f)$ 时
$$
     \langle C\Omega,[T(f),A]\Omega\rangle
       =\langle T(f)\Omega,A C^*\Omega\rangle
                         -\langle A^* C\Omega,T(f)\Omega\rangle .
$$
  两个外向量均在 $\operatorname{Dom}(1+H)^{1/2}$。故用 (3) 第二行，该项趋零。
* 由阶跃求导得到 $\mathfrak J_v$ 在 $u=0$ 上的积分。$uT_{vu}$ 项消失，可用上一行的真空表达，$u$ 乘近似恒等在 Fourier 端乘 $\ell$ 后一致有界并逐点趋零。$-v T_{vv}$ 项由切向形式的连续性取值。因果支撑上 $\lambda=1$，撤掉 $\lambda$ 后，该项为 $\langle C\Omega,K_L A\Omega\rangle-\langle A^*C\Omega,K_L\Omega\rangle$。后者由 (3) 第一行趋零。

导数项之和为零，得到 (5)。左楔对称的表述为
$$
        \lim_{L\to\infty}\langle B\Omega,K_L D\Omega\rangle
                   =\langle K B\Omega,D\Omega\rangle                \tag{6}
$$
对 $D\in M(W)$、$D\Omega,D^*\Omega\in\mathcal D_0$ 成立。可将 $u,v$ 同时反号、互换左右并取伴随，或在左楔用未来因果截面。两式中的 $\gamma$ 可取同一份，平台只需依赖于局域制备 $A,B$。

## 比较两份推进

先设 $h\ge0$，$0<s\le1$，写 $U=U_{sh}$。$U$ 保持 $\mathcal D_0$，因为 $h'$ 有界，[光面速度](../action/speed.md)只须 $p,H$ 的形式域。故[光面切向作用 (1)](null.md)也可由稠密性用于 $\mathcal D_0$，见该页的半侧平滑。取
$$
                C=U^* B U,\qquad D=U A U^* .
$$
半侧包含给 $C\in M(W)'$，$D\in M(W)$，两个伴随也满足前节的域条件。由推进 $V_t U V_t^*=U_{e^{-t}sh}$ 得 $K U-U K=s P_h U$ 于 $\operatorname{Dom}K\cap\operatorname{Dom}p$。因此 (5)、(6) 相减，配合切向作用，
$$
 \begin{aligned}
     \langle B\Omega,P_h U A\Omega\rangle
     &=\lim_{L\to\infty}
       \int \frac{g_L(v+sh(y))-g_L(v)}s
                    \langle B\Omega,T_{vv}(0,v,y) D\Omega\rangle\,dv\,dy ,
       \\
     g_L(v)&=v\beta(v/L).
 \end{aligned}                                                       \tag{7}
$$
$\gamma$ 在差的横向支撑上已为一。

可一致地对 $s$ 取极限。在 $v<0$ 区间，$T$ 可与 $B$ 移位，外向量为 $B^*D\Omega$。在 $v>0$ 区间，$T$ 可与 $D$ 移位，外向量为 $B D^*\Omega$。后一项可先将涂抹支撑放在 $W'$ 内，用从属将 $D$ 移位，再以 $\mathcal D_0$ 上的形式收缩到光面。前者同理。两外向量的 $(1+H)^{1/2}$ 范数一致有界，因 $B,B^*$ 光滑。对 $|v|\sim R$ 作光滑二进分带，(7) 的差商作为 $v/R,y$ 的函数有一致的各阶界，横向支撑固定，故两尾按 (4) 由 $O(R^{-5/4})$ 控制。固定紧部用 $U_{sh}\to1$ 在 $\mathcal D_0$ 上的强连续性，由能量相位的二次式即可。于是先令 $L\to\infty$ 再 $s\downarrow0$ 得 (1)。任意紧支实光滑 $h$ 可写成两个非负者之差，故结论成立。

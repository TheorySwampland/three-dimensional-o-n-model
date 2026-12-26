# 反向半径算子的两份 Bessel 边界条件

**研究推导，待复核。** 取三维自由 XY 在 $\beta_\chi$ 的 [W](../normalization.md)。用[反向支撑](../weakform/reverse.md)和[解析左逆](inverse.md)的外楔交记号，固定 $\theta\in\mathbb R$。记 $d=\Delta-1/2\in(0,1/4)$，$\nu=1-d$，$H=\mathsf M^2/4$ 为质量重数空间的能量。将[反向算子](../weakform/reverse.md#结论)写成
$$
       T_\theta=A_\theta+iC_\theta,\qquad
       V_\theta=A_\theta+C_\theta\mathcal L,\qquad
       (\mathcal Lf)(q)=\frac1\pi\mathrm{pv}
                       \int_0^\infty\frac{f(t)}{q-t}dt,\quad q=r^2 .
$$
$T_\theta,A_\theta,C_\theta$ 都交织质量与物理伸缩，$V_\theta$ 保持从下端开始的半径支撑。以下质量域用闭形式和算子域分别注明。

## 两个扩张

在 $X_a=L^2(\mathbb R_+,r^{2a-1}dr)$ 令 $\mathcal H_{2a}$ 为[高斯上定义的 Hankel 对合](../atlas/causal.md#标量的一次坐标)。在 $X_d$ 上取
$$
     \mathcal H_N=\mathcal H_{2d},\qquad
     \mathcal H_D=r^{2\nu}\mathcal H_{2(2-d)}r^{-2\nu},\qquad
     H_j=\mathcal H_j\,\frac{m^2}4\,\mathcal H_j\quad(j=N,D).
$$
两者都是酉对合，因乘 $r^{2\nu}$ 从 $X_{2-d}$ 到 $X_d$ 酉。$H_N=H_1$ 是磁一次能量。在 $C_c^\infty(0,\infty)$ 上两个 $H_j$ 都是
$$
              -\tfrac14(\partial_r^2+(2d-1)r^{-1}\partial_r)
                               =-(q\partial_q^2+d\partial_q).
$$
这一点由一次微分式及乘幂换元直接商消得到。也可与全部高斯配对，用高斯在质量平方图上的稠密性。$H_N$ 的算子核心可取 $e^{-a r^2}$ 的张成，$H_D$ 的可取 $r^{2\nu}e^{-a r^2}$ 的张成，$a>0$。前者在零端为 Neumann 型，$r^{2d-1}f'(r)\to0$；后者在零端为 Dirichlet 型，$f(0)=0$。这里的边界读数先在核心上给出；若需在整个算子域读取，积分 $(r^{2d-1}f')'=-4r^{2d-1}H_j f$ 并用 $0<d<1$，两份迹在算子图上连续，便可从核心延拓。

有精确酉等式
$$
            \boxed{\quad
             \cos(\pi d)+\sin(\pi d)\mathcal L
                               =-\mathcal H_N\mathcal H_D .
                   \quad}                                          \tag{1}
$$
确实用 $x=\log r$，乘 $e^{a x}$ 后取 Fourier 变换，$\mathcal H_{2a}$ 是 $\tau$ 反号后乘
$$
                2^{-i\tau}
                    \frac{\Gamma((a-i\tau)/2)}{\Gamma((a+i\tau)/2)} .
$$
在所有伸缩高斯上积分即得。$\mathcal H_D$ 的乘幂刚好抵消对数坐标密度变化。两份相乘，$\mathcal H_N\mathcal H_D$ 的乘子由 Gamma 反射式成为
$$
                   \frac{\sin(\pi(d+i\tau)/2)}
                        {\sin(\pi(d-i\tau)/2)} .
$$
它恰是 (1) 左侧乘子的相反数，见[半轴 Hilbert 核](../weakform/reverse.md#对数半径表示)。特别 (1) 左侧的酉把 $H_D$ 交织到 $H_N$。

在一次质量变量上令 $a_\theta=A_\theta\mathcal H_N,\ c_\theta=C_\theta\mathcal H_N$。于是
$$
      \boxed{\quad
       V_\theta=(a_\theta-\cot(\pi d)c_\theta)\mathcal H_N
                         -\csc(\pi d)c_\theta\mathcal H_D .
                  \quad}                                           \tag{2}
$$
两个括号外的质量嵌入均与物理质量、伸缩交织，故任意两者的伴随乘积都是标量乘恒等。这个结论由标量质量谱及伸缩的传递性得到，不要求每份都非零。

## 局部交织与反向虚移

在任意 $f\in C_c^\infty(0,\infty)$ 及每个整数 $n\ge1$，
$$
          V_\theta f\in\operatorname{Dom} H^n,\qquad
          H^n V_\theta f=V_\theta H_N^n f .                         \tag{3}
$$
因两份微分作用相同，且各次仍支在同一紧段，由 (2) 迭代即可。这里若撤去支撑离零的要求，两个扩张的边界条件便不能相互替代。

用 $v_\theta(z)$ 记 $V_\theta$ 在正半径的下半平面乘子，用 $\mathcal D,\mathfrak a_w$ 记[正半径算子笔](../atlas/pencil.md#结论)的共同形式域及
$\mathfrak a_w(b,c)=w^2\langle b,c\rangle+wB(b,c)+C(b,c)$。$C$ 与 $C_\theta$ 是不同对象。令 $D(w)=w^2+\nu^2$。则
$$
 \boxed{\quad
       \mathfrak a_{z+i}(b,v_\theta(z))
                =D(z+i)\langle b,v_\theta(z+2i)\rangle
             \qquad(\Im z<-2,\ b\in\mathcal D).
          \quad}                                                    \tag{4}
$$
而 $v_\theta(z)$ 在 $\Im z<-1$ 属 $\mathcal D$，并在该半平面按形式图全纯。

事实上对 $\Im z<-2$，取一次对数半径输入 $f_z(x)=\chi(x)e^{izx}$，$\chi$ 在 $x<0$ 恒一，在 $x>1$ 为零。可在两个算子图上同时用左端截断逼近，因各项至多是 $e^{-2x}$ 乘 $f_z$ 的前两阶导数。由 (3) 和反向支撑，在 $\log R=x<0$ 恰有
$$
      (V_\theta f_z)(x)=e^{izx}v_\theta(z),\qquad
      (\mathsf M^2 V_\theta f_z)(x)
                     =D(z+i)e^{i(z+2i)x}v_\theta(z+2i).
$$
这里 $\mathsf M^2=4H$。按[一次质量方程的局部测试](../atlas/pencil.md#用实际起始向量取得弱等式)，用支撑在 $x<0$ 的 $e^x\psi(x)b$ 测试，得到 (4)。若只要求 $\Im z<-1$，同样的左端截断在两份能量形式图上同时收敛，因为在紧支测试上能量是 $\tfrac14\|\partial_r f\|^2$，换元后只出现 $e^{-x}$。由 (2) 及局部截断，得到 $v_\theta(z)\in\mathcal D$。同一截断估计允许在紧子域内对 $z$ 求任意次导数，额外只付 $x$ 的多项式。将局部截断后的 $e^{izx}v_\theta(z)$ 再乘 $e^{-izx}$，在固定紧段用光滑乘子的图界，得到所称的形式图全纯性。

## 临界能量线上的精确值

设 $\mu_\theta(k)$ 是质量嵌入 $a_\theta+k c_\theta$ 的算子范数平方，$k$ 可复。对几乎每个实 $t$，
$$
 \boxed{\quad
   \mathfrak a_t[v_\theta(t-i)]
       =(t^2+\nu^2)\,
           \mu_\theta\left(\cot\!\frac{\pi(\nu+it)}2\right).
             \quad}                                                 \tag{5}
$$
这里 $\mu_\theta$ 只是一个标量二次式。(5) 尤其给出 $v_\theta(t-i)\in\mathcal D$ 于几乎处处。由[一次投影的下界](../atlas/pencil.md#一次投影下界)及[解析左逆](inverse.md#结论)，右端不小于 $(t^2+\nu^2)r_\theta^2$。

为证 (5)，取一次对数半径输入 $f=e^x\psi(x)$，$\psi$ 光滑紧支。由反向支撑，$V_\theta f$ 在半径零端有正距离，而正无穷可用半径截断在能量图逼近。于是
$$
 \|\mathsf M V_\theta f\|^2
                  =\int \mathfrak a_t[v_\theta(t-i)]
                                             |\widehat\psi(t)|^2dt . \tag{6}
$$
具体地，$e^{-x}V_\theta f$ 的 Fourier 变换就是 $v_\theta(t-i)\widehat\psi(t)$，由反向半轴的加权乘子公式得到。对 $V_\theta f$ 先作大半径截断，再用[闭形式](../modular/pencil.md#闭包和紧支撑)恢复 (6)。截断在能量图强趋恒等由有界半径核心和[径向相位的图界](../modular/pencil.md#局部相位的精确系数)成立。

另一方面按 (2)，$\|\mathsf M V_\theta f\|$ 是
$$
       \left\|m(a_\theta-\cot(\pi d)c_\theta)\mathcal H_N f
                          -m\csc(\pi d)c_\theta\mathcal H_D f\right\|
$$
在物理质量表示中的范数。严格地，式中 $m$ 先乘在标量质量输入上，再由相应嵌入作用。以对数质量的 Fourier 变换读，$m\mathcal H_j f$ 的频率 $-t$ 是 $\widehat\psi(t)$ 乘
$$
      c_j(t)=2^{1+it}
              \frac{\Gamma((a_j+1+it)/2)}{\Gamma((a_j-1-it)/2)},
                 \qquad a_N=d,\quad a_D=2-d .
$$
确实未加 $m$ 的 Hankel 公式可对这类输入移到质量频率 $-t+i$，因为右端是快降函数，近零是常数或 $m^{2\nu}$ 乘光滑函数；快降可按 Bessel 核在支撑内反复分部积分，如[核的有界性](angular.md#轮廓的一致控制)。频率反号后 $f$ 的变换在 $t-i$ 处正是 $\widehat\psi(t)$。由 Gamma 递推，$|c_N(t)|^2=|c_D(t)|^2=t^2+\nu^2$。由同一反射式，
$$
     -\cot(\pi d)-\csc(\pi d)c_D(t)/c_N(t)
                              =\cot\!\frac{\pi(\nu+it)}2 .
$$
两质量嵌入的 Gram 矩阵为标量常阵，故这一边的能量正是 (5) 右端乘 $|\widehat\psi|^2$ 的积分。与 (6) 比较，取一枚非零 $\psi$ 再用其平移作极化。由 Fourier 唯一性及 $\widehat\psi$ 几乎处处非零，得 (5)。

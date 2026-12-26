# 绝对点费用的有序侧远距常数

**研究推导，待复核。** 采用[原格逐点乘子的大荷式](absolute.md#结论)，固定物理质量平方平移 $t$。这里先作连续变分计算，最后给出在真实交换下读出平台的判据。设 $C=e^2/(4\pi^2)$ 且 $W=w_{t+}>0$。由[连续恒源在零点的二次项 (2)](../guard/equality.md#结论)，
$$
       \beta_0 |u|^2\le A(t,u)\le\beta |u|^2,\qquad
       \beta_0=(2C)^{-1},\qquad \beta=(2CW)^{-1}.
$$

## 单荷常数与壳费用

记 $g_b(y)=by/(4\pi|y|^3)$，$J_t(v)=A(t,v)-\beta_0|v|^2$，$\lambda=\sqrt{4\pi}\alpha$。令
$$
  \Psi_t(b)=j_t(b)+c(b)+\int_{|y|>1} J_t(g_b(y))\,dy,\qquad
  \Psi_t(0)=0,
$$
其中 $j_t,c$ 为[径向减除式 (2)](excision.md#换到原格点乘子)中的两项。因此
$$
 \begin{aligned}
    \Psi_t(b)
       &=\Theta_t(b)+\int_{|y|>1}A(t,g_b(y))\,dy\\
       &=|b|^{3/2}\Psi_t(1),\\
    \Psi_t(1)
       &=\frac1{4\sqrt\pi}\int_0^\infty
          \left[J_t(qe_1)-\int_0^1 W_u(qe_1)\,\frac{du}u\right]
                                                    q^{-5/2}dq .
 \end{aligned}                                                       \tag{1}
$$
$W_u$ 是[布朗桥的常场密度](field.md#结论)，与零质量原子 $W$ 不同。确实球外 Maxwell 积分为 $b^2/(8\pi C)$，再按[时长减除](hot.md#径向有限部分)合入 $c(b)$，取 $q=|b|/(4\pi |y|^2)$ 即得末式。该积分绝对收敛，在零点方括号为 $O_t(q^2)$，在无穷处由[强磁场统一式](../localcost/mesh.md#结论)为 $O_t(q^{4/3}\log^k(2+q))$。当 $t\to+\infty$ 的有限常数见[大正质量式 (6)](hot.md#径向有限部分)。

取互异 $z_i$ 和非零 $b_i$，$\sum b_i=0$，令 $\rho_D=\sum b_i\delta_{Dz_i}$。由[正留数的远距公式 (2)](../dilution/residue.md#结论)加上 (1)，
$$
  \boxed{\quad
      \min_v\mathcal E_{\rho_D,t}(v)=\sum_i\Psi_t(b_i)
          +\frac1{4\pi CW D}
              \sum_{i<j}\frac{b_i b_j}{|z_i-z_j|}
                              +o(D^{-1}).
      \quad}                                                        \tag{2}
$$
同一页的强缓增分布变分极限只需在 $I_D-H_\infty$ 处用 $\mathcal E_{\rho_D,t}-\sum_i\Psi_t(b_i)$，二者精确相等。因此可以对[真实逐点乘法定标的场](absolute.md#结论)直接减去各自的 $\Psi_t$，在 $N,L$ 内极限后送 $D\to\infty$，速度为 $L^3/D$，保留交叉项而无需同模参考对。

给定 $r>0$ 使各半径 $r$ 的原坐标球互离。对所有满足
$\mathcal E_{\rho_D,t}(v)\le \min\mathcal E_{\rho_D,t}+D^{-1}$
的场，记 $\Omega_{r,D}=\{y:\min_i|y-Dz_i|\ge rD\}$，则
$$
      \boxed{\quad
        \int_{\Omega_{r,D}} |v|^2\,dy\le K_{r,\rho,t}/D .
       \quad}                                                       \tag{3}
$$
确实在每个球内，按[逐层非负性](../match/part.md#非负的球壳增量)，单端贡献至少是
$$
               \Psi_t(b_i)-\int_{|y|>rD} A(t,g_{b_i})\,dy
                         \ \ge\ \Psi_t(b_i)-\frac{\beta b_i^2}{4\pi rD}.
$$
总和与 (2) 相减，再用 $A(t,v)\ge\beta_0|v|^2$ 即得 (3)。特别对间距 $10D$ 的 $b,-b$ 在各自 $1.5D$ 至 $3.5D$ 的壳带可用 (3)。按[径向端的紧支逼近](../match/part.md#试场逼近)，可取紧支、点外光滑且点旁精确径向的近极小场，容许误差任意小于 $1/D$，仍有相同的界。

## 与热变化相容

对 $t\le T$ 且 $w_{t+}>0$，
$$
    \Psi_t(1)-\Psi_T(1)=
       \frac1{4\sqrt\pi}\int_0^\infty
                   \big[A(t,qe_1)-A(T,qe_1)\big] q^{-5/2}\,dq
          \ \ge\ 0 .                                                \tag{4}
$$
并且这份常数在 $[t,T]$ 绝对连续。对固定 $q$，由[固定密度热压强的凸性](../localcost/growth.md#先提高质量再以凸性返回)，$A(s,qe_1)$ 关于 $s$ 是两份实轴有限凸函数之差，故在该紧段绝对连续。按[质量序](../convex/constant.md#结论)，可在 (4) 右端以 $\int_t^T -\partial_s A(s,qe_1)\,ds$ 替换括号并用 Tonelli。导数在可导处由单侧差商读出，其余点置零即可。对积测度几乎处处非负，(4) 有限，故对几乎每个 $s$ 有
$$
    -\partial_s\Psi_s(1)=
           \frac1{4\sqrt\pi}\int_0^\infty
                     [-\partial_s A(s,qe_1)]q^{-5/2}\,dq.
$$
不需要把任一固定小磁密度的热导数上界作到全体 $s$ 一致。

## 真实平台的读法

按[开孔外部](cavity.md#开孔和结论)所用的逐层单侧真空，取 $t_N\to t$。仍假设 $\liminf_N A_{1,N}>0$。这蕴含 $W>0$。由[平台与定层留数 (1)](../match/phase.md#点荷的有序判据)的定层证明，取定标的物理间隔在 $[1,2]$，点的反射范数一致有界，故定层所用侧的零动量系数有正下界，再由[定层到连续的比较 (2)](../guard/physical.md#结论)即可。

写 $S_{m,N}(x)$ 为 $m,-m$ 两枚点乘 $\mathcal Z_{m,N}\mathcal Z_{-m,N}$ 后的二点，$x$ 按格步计，$A_{m,N}^2=\lim_{|x|\to\infty}S_{m,N}(x)$。固定 $b\ne0$，$m/L^2\to b$，$\epsilon l_D/L\to 10D$。真实问题只需下面一条交换下界
$$
 \liminf_{D\to\infty}\liminf_{N,L\to\infty}
         L^{-3}\log\frac{A_{m,N}^2}{S_{m,N}(l_D e_1)}
                                                    \ge0 .          \tag{5}
$$
在本页把 (5) 作为输入。分子也可用远距裸配分极限，分母同样去定标。若比较的是把 Maxwell 自能和交叉项都去掉的 $H$，只差 $O_b(1/D)$，因为 $m^2G(l_D e_1)/c=O_b(L^3/D)$。轴向反射给相反的不等号，见[二点的轴向下界](../diagonal/exterior.md#结论)。因此 (5) 蕴含
$$
 \boxed{\qquad
    \lim_{N,\,|m|\to\infty}-|m|^{-3/2}\log A_{m,N}=\Psi_t(1).
       \qquad}                                                      \tag{6}
$$
证明只要取 $L=\sqrt{|m|}$，固定 $D$ 用[逐点定标 (2)](absolute.md#结论)和 (2) 计算 $-L^{-3}\log S_{m,N}(l_D e_1)$，送 $D\to\infty$ 得 $2\Psi_t(1)$。此处反号由偶性省去。在 $a_1(t\sigma)>0$ 的连续侧上，若 (5) 对其实现列成立，则
$$
          \lim_{|m|\to\infty} -|m|^{-3/2}\log a_m(t\sigma)
                         =\Psi_t(1).
$$
取每个固定 $m$ 的[平台传递](../match/phase.md#点荷的有序判据)，使 $A_{m,N}/a_m(t\sigma)$ 足够接近一，按对角列用 (6)。式 (6) 同样适用于轴向任意 $\epsilon |x|/\sqrt{|m|}\to\infty$ 的 $S_{m,N}(x)^{1/2}$，因为它位于平台振幅与每个固定大 $D$ 的轴向参考二点平方根之间，轴向单调性由正转移给出。

## 任意方向的远距列

对 $m/L^2\to b\ne0$ 及 $\epsilon|x|/L\to\infty$，若 (5) 分子改成 $S_{m,N}(x)$ 后仍有同样下界，则
$$
             \lim_{N,L\to\infty}
                  -\frac{\log S_{m,N}(x)}{2L^3}=\Psi_t(b).          \tag{7}
$$
这里在每个 $D$，(5) 分母可取任意 $\epsilon y_D/L\to10D e_1$，特别可为远端交换使 $x-y_D$ 在三个方向都是 $5^N$ 的整数倍。分母的内极限由[逐点绝对配分](absolute.md#结论)和 (2) 决定。上界只需任取最大绝对分量 $x_i$，用垂直该轴并平分两端的格镜面作 Cauchy，
$$
               S_{m,N}(x)\le S_{m,N}(|x_i|e_i)
                              \le S_{m,N}(l_D e_1).
$$
第一步两份镜像只在该轴向分开，坐标整面及半格面反射均可用。第二步取固定 $D$ 后的充分大下标，用 $|x_i|\ge |x|/\sqrt3$ 及轴向单调性。结合 (5) 的上述版本，再送 $D\to\infty$ 即得 (7)。[任意距离外部界](shell.md#结论)只给交换中开孔模型所需的一侧估计，真实内球的交换下界是另一项输入。

# 保持磁二点的直线报告在开桥后几乎不变

**研究推导，待复核。** 本页用[一根空轴的直线报告](oneaxis.md)，在 W 的纯牛顿纪录上给出同一份终局资料的三个性质。给定资料以后，唯一空轴 $X$ 的磁窗仍趋于原高斯律。横色 $Y$ 上已知全部磁窗，真平方张量的未知部分却恰好是 $X$ 的 Wick 平方乘单位阵。在实际开桥后读横色，终局资料的边缘渐近不变，开桥时间还受这份资料中的逐点半径限制。

## 一根空轴下的指定配对

有限铁磁球面图上写 $s_i=(X_i,Y_i)$，这里 $X_i$ 不含 $\sqrt2$，$X(a)=\sum_i a_iX_i$。允许在 $Y$ 上有逐点实场与非正二次项。对当前律 $\pi$ 记
$$
 V_\pi(a,b)=\pi(X(a)X(b)),\qquad V_\pi(a)=V_\pi(a,a),\qquad
 \Delta_\pi(a)=V_\pi(a)^2-\pi(X(a)^4)/3 .
$$
给出 $Y$ 后，$X$ 为平方半径 $1-|Y_i|^2$ 的零场 Ising 图。对这张图开任意条给定配对的路径，按 $\pi$ 的 $Y$ 边缘积分，记所得归一质量为 $\Pi_\pi(ab,cd,\ldots)$。每一对实际 $X$ 坐标比[普通复腿](../traceaxis/active.md#普通链的绝对时间)的路径权少一个因子二。给定 $Y$ 开路径和在带上述实场的球面图上开 $X$ 路相同，由[平方半径的卷积](../traceaxis/color.md#一份公共的底层测度)或逐项配对即得。

对任意 $0\le a,b,c,d\le f$ 有
$$
 \boxed{\qquad
   |\Pi_\pi(ab,cd)-V_\pi(a,b)V_\pi(c,d)|
                              \le 3\Delta_\pi(f).
       \qquad}                                                       \tag{1}
$$
这里允许所选窗随给出的资料改变。确实[一根空轴的二次型](../reconnect/emptyaxis.md#指定接法的二次型)给
$$
 \begin{aligned}
 C_\pi(a,b;c,d)
   &=\tfrac12\big[
        V_\pi(a,c)V_\pi(b,d)+V_\pi(a,d)V_\pi(b,c)\\
   &\hspace{47mm} -\Pi_\pi(ac,bd)-\Pi_\pi(ad,bc)\big],\\
                 C_\pi(a,b;u,u)&\ge0
                         \qquad(a,b\ge0,\ u\text{ 任意实窗}).
 \end{aligned}
$$
于是对 $0\le u\le f$，
$$
        C_\pi(a,b;u,u)\le C_\pi(f,f;u,u)
               =C_\pi(u,u;f,f)\le C_\pi(f,f;f,f)=\Delta_\pi(f).
$$
对 $u$ 用二次型 Cauchy，再把三种 $C_\pi$ 的两项之和减去第三项，就得到 (1)。对[连续直线报告](tangentline.md#软投影和极限)的终局也成立。可对 $\Pi_\pi$ 的每一项用给定 $Y$ 的指定配对质量的鞅收敛，有限图上它们由对应磁词的绝对上界控制。这里只用高斯报告，未对额外仿射因子主张指定接法的比较。

## 报告的选择

以下固定有限整数 $N\ge3$。在三维最近邻零场模型的[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，假设 W，取[纯牛顿平台](../plateau/selector.md)的一列可积纪录。用有限偶周期图作报告，先取热力学极限，再取格距极限。以下收敛也可在相应的有限图对角列上实现。取有界开盒 $O$，固定非负光滑紧支函数 $F$，在 $\bar O$ 邻域为一。磁窗以
$$
       f_i=\frac{\sqrt2\,F(i/R)}{R^3\sqrt{g_R}},\qquad
       a_i=\frac{\sqrt2\,A(i/R)}{R^3\sqrt{g_R}}
$$
为例，$A\in C_c^\infty(O)$，其它小写窗同理。记初始图为 $\mu$，牛顿协方差为 $G$。有 $V_\mu(f)\to G(F,F)>0$，$\Delta_\mu(f)\to0$，所有固定磁窗有全部固定阶一致矩。

先用[同时记录全部正交坐标 (5)](../../continuity/last-axis.md#同时记录所有正交坐标)。按该页先将 $f$ 除以 $\sqrt{V_\mu(f)}$。取报告时长足够缓慢地趋于无穷，使初段后验 $\nu$ 有
$$
  \mathbb E|V_\nu(f)-V_\mu(f)|^2=o(1),\qquad
       \mathbb E\operatorname{Var}_\nu(Y^j(a))=o(1)
                              \quad(1\le j\le N-1).
$$
确实只需 $(e^{2T}-1)\Delta_\mu(f)\to0$ 及 $1/T\to0$。再从 $\nu$ 开始作[保存 $V(f)$ 的直线报告](oneaxis.md#终局圆周)，用全部 $Y$ 轴，至终局。以 $\mathcal F$ 表两段全部历史，$\pi$ 表终局后验。在每点有 $\mathcal F$ 可测的单位向量 $e_i$ 和 $y_i\perp e_i$，使
$$
       Y_i=y_i+x_i e_i,\qquad X_i^2+x_i^2=1-|y_i|^2 .               \tag{2}
$$
若 $Y_i$ 全知，取 $y_i=Y_i$ 及任一可测的垂直单位向量，此时 $x_i=0$。

对每个确定的 $a,b$，所有有限 $p\ge1$ 下
$$
 \begin{aligned}
   \|Y^j(a)-\pi(Y^j(a))\|_p&\longrightarrow0,\\
   \|V_\pi(a,b)-G(A,B)\|_p&\longrightarrow0,\qquad
                              \|\Delta_\pi(f)\|_p\longrightarrow0 .
 \end{aligned}                                                       \tag{3}
$$
首行由初段保证及高矩插值。其次 $V_\pi(f)=V_\nu(f)$，故
$\mathbb E\Delta_\pi(f)=\Delta_\mu(f)+\operatorname{Var} V_\nu(f)=o(1)$。
对 $0\le a\le f$，由[同阶亏损比较](oneaxis.md#同阶累积量的比较)有
$\operatorname{Var} V_\pi(a)\le\mathbb E\Delta_\pi(a)\le\mathbb E\Delta_\pi(f)$。
极化及各测试的高阶矩给出 (3)。

给定报告以后，$X$ 的任意固定有限套磁窗的全部混合矩按所有有限 $p$ 的平均误差趋于原高斯矩。对非负 $a\le f$，后验对称，特征函数有实稳定多项式逼近。由[同阶累积量的比较](oneaxis.md#同阶累积量的比较)，
$$
       |\kappa_{2m,\pi}(X(a))|\le|\kappa_{2m,\pi}(X(f))|
                                      \le C_m\Delta_\pi(f)^{m/2}
                                \qquad(m\ge2).
$$
末个不等式在实根逼近上是
$\sum |\rho|^{-2m}\le(\sum|\rho|^{-4})^{m/2}$，根按重数计；再取后验的极限。混合式对非负窗的和取极化，带号窗拆正负部即可。

## 开桥后的资料

在真实零场图上开给定接法的普通桥，再在剩余半径上抽自旋，对其 $Y$ 分量使用上面的同一套报告核。以下桥的端窗非负，各有正质量；桥测度按其总质量归一。允许下列三种选择。

* 任意一桥。
* 任意两桥，指定哪两个端窗相接。
* 固定任意多桥，全部端窗相同。

则报告的边缘相对真空报告律的密度在所有有限 $p$ 下趋于一，因而可以将两种报告耦合到以趋一概率完全相同。确实只需写出有限图中的密度
$$
             \frac{\Pi_\pi(ab,cd,\ldots)}{\Pi_\mu(ab,cd,\ldots)} .
                                                                    \tag{4}
$$
在原图给定 $Y$，从余下唯一的 $X$ 轴开路径，配分比恰好消掉原来的条件配分。故得到的 $Y$ 分布与先开普通桥、再抽余图自旋的 $Y$ 边缘相同。报告只依赖 $Y$ 与独立随机性，条件化即得 (4)。一桥用 (3)，两桥用 (1)、(3)。同一端窗的 $k$ 条桥质量等于相应的 $2k$ 阶矩除以 $(2k-1)!!$，用上一节的高斯矩即可。

在开桥后的资料下，记 $T_i$ 为全部实际时间之和，$Y^*_i,X_i^*$ 为余图自旋。则几乎处处同时有
$$
       Y_i^*=y_i+x_i^*e_i,\qquad
           (X_i^*)^2+(x_i^*)^2+T_i=1-|y_i|^2 .
                                                                    \tag{5}
$$
这里无需渐近。事实上余图 $Y^*$ 和报告的联合法则相对原 $Y$ 与报告的联合法则绝对连续，由给定 $Y$ 的 Ising 路径质量加权即得。因此 (2) 的直线约束仍成立，半径等式来自实际删量。若原报告已完全确定 $Y_i$，则 $x_i^*=0$。特别终局资料给出了所有位置的共同时间上界，即使两桥相交也是如此。

## 终局真平方的残差

取实 $v\in C_c^\infty(O)$，写 $v_i=v(i/R)$，$m_R=R^3b_R,\ \alpha=1/\sqrt2$，令
$$
  D_Y(v)=\frac1{\alpha m_R}
       \sum_i v_i\big(Y_iY_i^{\mathsf T}-I_{N-1}/N\big).
$$
用同一份紧支光滑近似单位 $\eta_{\ell,z}$ 定义
$$
 Q_{X,\ell}(v)=\frac12\int v(z)
       \big[X(\eta_{\ell,z})^2-G(\eta_{\ell,z},\eta_{\ell,z})\big]dz ,
$$
其中磁窗内的连续函数均转为前述格点权。取 $\ell$ 足够小，使在 $v$ 的支撑内所有这些窗都落于 $O$。用 $\simeq$ 表按先热力学、再格距、最后 $\ell\downarrow0$ 的次序，所有有限 $p$ 的平均误差趋零。则
$$
 \boxed{\qquad
      D_Y(v)-\pi(D_Y(v))\simeq -\frac1N I_{N-1}\,Q_{X,\ell}(v).
                 \qquad}                                           \tag{6}
$$
由[纯张量的联合律](../frequency/residual.md#等式)或[点分裂证明](../thickness/square.md#总平方半径为一时)，$D_Y$ 等于 $Y$ 各方向的平滑 Wick 乘积矩阵的一半，减去 $I_{N-1}/N$ 乘全部轴的平滑 Wick 平方和的一半，误差满足 $\simeq$。固定 $\ell$ 时，(3) 使每个 $Y$ 磁窗的乘积与其终局预测之差趋零，而每个 $X$ 的平滑 Wick 平方预测趋零。对平滑中心积分可用固定 $\ell$ 的高矩支配，或先作 Riemann 和。由条件 Jensen 即得 (6)。

特别对 $0\le a,b\le f$，令
$$
       P_A(z)=\int G(z,w)A(w)\,dw,\qquad
       c_{AB}(v)=\int v(z)P_A(z)P_B(z)\,dz .
$$
有以下只含终局条件协方差的公式，收敛在所有固定有限 $p$ 的平均下，
$$
 \boxed{\quad
   \frac1{\alpha m_R}\sum_i v_i
      \left[d_i e_ie_i^{\mathsf T}
                 +u_i(e_iy_i^{\mathsf T}+y_i e_i^{\mathsf T})\right]
           \longrightarrow -\frac{c_{AB}(v)}N\,I_{N-1},
       \quad}                                                       \tag{7}
$$
其中
$$
       d_i=\operatorname{Cov}_\pi(X(a)X(b),x_i^2),\qquad
       u_i=\operatorname{Cov}_\pi(X(a)X(b),x_i).
$$
事实上左侧等于 $\operatorname{Cov}_\pi(X(a)X(b),D_Y(v))$，把 (6) 乘两根磁腿再条件化，上一节之前的条件高斯矩给 $c_{AB}$。特别在固定 $\ell$ 后，两种跨接方式消去平滑 Wick 平方前的二分之一。$c_{AB}$ 在所给尺度次序下取极限后不再含 $\ell$，故 (7) 本身只取体积及格距极限。

因此用 (5) 的一条桥偏置，终局资料所见的真 $Y$ 平方条件均值必须有一份各向同性的位移。未归一的位移正是 (7)，按条件桥质量归一时再除 $V_\pi(a,b)$，它在 $G(A,B)>0$ 时依概率趋于正数。每个单点矩阵在 $e_i^\perp$ 上的压缩为零，取迹时混合项也完全消失，但格点间不同的 $e_i$ 可以共同给出满秩极限。(7) 尚未排除这种情形。

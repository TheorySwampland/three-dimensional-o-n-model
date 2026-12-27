# 分离小盒上的自由参考二阶密度

**原格推导，待复核。** 三维临界最近邻自由 XY，用[两处删键与正交反射](../twoleg/strip.md)、[局部制备及自然锥](../twoleg/outside.md)，不要求 W。取原格坐标 $(x,z,t)$，以 $x$ 作第一个时间方向，以 $\rho$ 表翻转 $z$。$P$ 为全格律。取 $I$ 为 $\{x\le-cn\}\cap Q_{Cn}$ 内任意一批删弱，保持 $z$ 反射对称，$b_I$ 是所得律对 $P$ 的归一密度。$0\le f\le1$ 是任意只读 $\{x\le-cn\}$ 的真角测试，无需关于 $z$ 对称。记 $a=b_I f$。

## 密度的平方

在 $x,z\ge cn$ 的区域取一只紧格盒 $V\subset Q_{Cn}$。$W$ 是盒内任意真角表，离盒边至少 $c n$。$\lambda$ 是在 $V$ 的诱导图上取自由律时 $W$ 的边缘。固定 $0<c<C<\infty$，$n\to\infty$。令
$$
                       g=\frac{d(aP)_W}{d\lambda}.
$$
则
$$
     \boxed{\qquad \|g\|_{L^2(\lambda)}\le C_0,\qquad
          E_P a\longrightarrow0\quad\Longrightarrow\quad
                        \|g\|_{L^2(\lambda)}\longrightarrow0 .
                  \qquad}                                       \tag{1}
$$
特别可取 $W$ 为整个内部的一张闭立方壳，所读角数没有固定上界。盒和读数可以随 $n$ 改变。$g$ 是相对**自由参考**的密度，和给定 $W$ 后 $a$ 在 $P$ 里的条件均值相差 $dP_W/d\lambda$。

令 $\Pi=\{x=0\}$。按[分离的两次删键 (2)](../twoleg/outside.md#中面以外和中面外部)，
$\|E_P[b_I\mid\Pi]\|_2\le C_1$。又按[联合删边上界 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)，
$$
              P_W\le C_2\lambda,\qquad
              P_{W,\rho W}\le C_2\lambda\otimes\rho\lambda
$$
只须切出 $V,\rho V$，固定比例余量处的曲率费用由[全尺度曲率](../cofinal/bound.md)及分片控制。故对 $W$ 上任意有界 $h$，由 $\Pi$ 的分隔，
$$
          |E_P[a h]|
               \le C_1\|h\|_{L^2(P_W)}
               \le C_3\|h\|_{L^2(\lambda)}.
$$
这先给 (1) 第一个界。再取 $H=g\,\rho g$。有
$$
     E_P H\le C_2(E_P a)^2,\qquad
     E_P H^2\le C_2\|g\|_{L^2(\lambda)}^4\le C_4.
$$

假定 $E_Pa\to0$。对 $u=E_P[H\mid\Pi]$，沿任一磁聚点及超滤，$[u]$ 在物理真空生成空间 $\mathcal K_0$ 的投影属于 $z$ 正楔的自然锥。具体用[另一方向的反射正性 (7)](../twoleg/outside.md#另一个方向上的反射正性)，在空间镜两侧插入互为镜像复共轭的一对实际有界算子，在原格上给定 $z=0$ 真面，$H$ 的两因子给模平方。这里只需要实际配对的非负性及 $\|u\|_2$ 一致有界。
虽无 $g$ 的统一上确界，逐格可先截幅 $g$ 后作此配对，再用 $H\in L^2(P)$ 及条件期望收缩去掉截幅。在物理强实现时的向量误差乘 $\|u\|_2$ 即可。因 $\langle\Omega,[u]\rangle=0$，对自然锥配对作一次极化，物理投影为零。$[E_P[b_I\mid\Pi]]$ 属于 $\mathcal K_0$，由[局部制备 (1)](../twoleg/outside.md#结论)。于是沿原列
$$
              E_P[b_I H]=
              \big\langle E_P[b_I\mid\Pi],u\big\rangle\longrightarrow0.
$$
最后 $b_IP$ 在 $z$ 镜上保持两侧条件独立且同律，因而
$$
        \|g\|_{L^2(\lambda)}^4=(E_P[a g])^2
                  \le (E_P[b_I g])^2\le E_P[b_I H]\ \longrightarrow 0 .
$$
这证 (1)。当 $f$ 无界支撑时仍只用 $a\le b_I$ 和 $\Pi$ 的分隔，$H$ 是紧支读数。

因此若 $A_n$ 只读 $W$，$\|A_n\|_{L^2(\lambda)}\le1$，则 $E_P[a A_n]\to0$，可取复值测试。若把指数二换成小于二的数，此步不再由 (1) 直接给出。

## 远处的局部操作

令 $W=\partial Q_l(y)$，$V=Q_{4l}(y)$，几何如上。$A$ 是 $Q_{l/2}(y)$ 内任意只改局部权的可积插入，以 $h(W)=E_P[A\mid W]$ 表其内侧预测，核由 $W$ 分隔，和 $\lambda$ 所用的自由图完全相同。则
$$
                   E_P[a A]=\int g h\,d\lambda .
$$
先只要求固定格距下所有出现的积分存在。即使 $\|h\|_{L^2(\lambda)}$ 未给出，亦有
$$
 \boxed{\qquad
        |E_P[a A]|
           \le L\,E_P a+
                      C_5\int_{\{|h|>L\}}|h|\,d\lambda
                        \qquad (L>0).
             \qquad}                                              \tag{2}
$$
这里第二项的常数只依赖几何。确实对 $k=|h|\mathbf1_{\{|h|>L\}}$，关于 $x=0$ 的反射 $\vartheta$ 给
$$
    E_P[a k]\le \|E_P[b_I\mid\Pi]\|_2
                          (E_P[k\,\vartheta k])^{1/2}
                   \le C_5\int k\,d\lambda .
$$
末步切出 $V,\vartheta V$。这一条是[单边留隙后的估计](../copy/slit.md)的同一用法，甚至无需 $I$ 关于 $z$ 对称。截断后那项按 $L E_Pa$ 上盖即可。

例如 $A$ 是支在盒内时间 $t=y_t$ 上的局部量子收缩的整数切口，$\|h\|_{L^1(\lambda)}$ 由[两侧积分 (2)](../twoleg/slit.md#结论)控制。若能在一片固定开区中的这些切口上证 $\lambda$ 下的一致可积，则对任意上述 $f$ 可以用 (2) 令所有相应配对趋零。只有一阶上界尚不足以用 (2) 去掉尾部。把 $g$ 对 $\lambda$ 的二阶收敛改成 $P_W$ 下条件均值的二阶收敛，同样需要处理自由参考分母。

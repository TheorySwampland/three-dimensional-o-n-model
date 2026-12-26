# 单流谱在二倍磁质量附近的定量下界

**条件定理，研究推导待复核。** 在[分离单流谱底](edge.md)的设定下，只用临界标准柱曲率有界。$R m_{\rm ax}(b_R)\to\mu\in[0,A]$，$\sigma_\parallel$、$\sigma_\perp$ 分别为法向与每个切向点流的正能量谱测度。存在只依赖 $A$ 及上述输入的常数，使
$$
     \boxed{\quad
      \min_{\alpha=\parallel,\perp}
       \sigma_\alpha([2\mu,2\mu+\delta])
                  \ \ge\ c\exp\{-C\delta^{-2}\log^2(e/\delta)\}
                        \qquad(0<\delta\le1).
           \quad}                                                   \tag{1}
$$
特别对分离时间 $u\ge1$，
$$
    c\exp\{-2\mu u-C[u\log(eu)]^{2/3}\}
                  \le C_\alpha(u)\le C e^{-2\mu u}.                \tag{2}
$$
常数并未显式计算。下界不要求有粒子极点，也不将临界归一磁场的有效谱底当作输入。证明先在已经取得的任一缩放谱上工作，最后说明格点量词。

## 选取外态

固定 $\delta$，置 $s=\delta^2$，将格距分母先换为 $\lfloor sR\rfloor$，新物理质量为 $s\mu$。新坐标中带撇的两流点谱满足
$$
             \sigma_\alpha'([0,s D])=s^4\sigma_\alpha([0,D])
                       \qquad(D\ge0).
$$
这是沿相同原列计算的分离二点 $C_\alpha'(u)=s^4 C_\alpha(su)$ 及正 Laplace 测度的唯一性。整数取整的偏差由[正时间能带插值](rate.md#同一升温列的真实质量)消去。更换尺度只为使物理坐标中的带荷片半径随 $\delta$ 缩小。此处先固定 $\delta$ 再取格距极限。

在新坐标中使用[固定平面片的低能低动量下界 (2)](single.md#同时取小动量和小能窗)。按该页末尾取实时间涂抹后的带荷片 $B=V(v)$，固定物理支撑。以 $\Psi$ 表 $B^*\Omega$ 在
$$
                  E\le s(\mu+\delta/100),\qquad
                    |\mathbf p|\le s\delta/100
$$
的联合投影。于是
$$
              c_A(s\delta)^{12}\le\|\Psi\|^2
                    =\langle\Omega,B\Psi\rangle\le C_A .           \tag{3}
$$
在[有限能量直和](plate.md#共同的有限能量空间)中用真正的温和交换子
$$
  C(t,\mathbf x)=
         \langle\Omega,J^{\prime0}(t/s,\mathbf x/s)B\Psi\rangle
                  -\langle B^*\Omega,J^{\prime0}(t/s,\mathbf x/s)\Psi\rangle .
$$
由[轴向局域性及荷跳跃 (8)、(9)](edge.md#真正的温和交换子)，它是光滑有界函数，满足
$$
     C(t,\mathbf x)=0\quad (|\mathbf x|_\infty>|t|+a s),\qquad
         \int_{\mathbb R^2} C(t,\mathbf x)\,d^2\mathbf x
                                                   =s^2\|\Psi\|^2 . \tag{4}
$$
$a$ 及函数上界都一致于 $\mu\le A$ 和 $\delta$。确实 $B$ 的固定 Gevrey 时间窗使 $B\Psi,B^*\Omega$ 的各能量矩仅依赖相同的能带上界，点流带间代价二次多项式即可吸收。

设 $d=2\mu+\delta$。在第一项插入 $P=\mathbf1_{H'\le s d}$，所得函数记为 $C_0$。则
$$
             \|C_0\|_\infty\le C_A
             \sigma_\parallel^\prime([2s\mu,sd])^{1/2}=C_A s^2\lambda .        \tag{5}
$$
这里 $\lambda=\sigma_\parallel([2\mu,d])^{1/2}$。把新坐标中的频动量除以 $s$ 后，回到原坐标。由[原格谱下界的传递](edge.md#下界与辅助场)单流谱在 $2\mu$ 以下为零。余下第一项的时间频率至少为 $d$。第二项的转移频动量 $(\omega,\mathbf k)$ 满足
$$
                   \omega\le\mu+\delta/50-|\mathbf k| .
$$
这是外态的能量和动量范围及联合谱锥 $H\ge|\mathbf P|$ 的结果。两项支撑均可按[逐带的平移谱定理](commutator.md#把引理用于局部电流)读取。

## 带宽与 Ward 读数

取[定量传播](propagate.md)所用的偶乘子 $\eta$，令 $\epsilon_0=c_*\delta,\ \rho=c_*\delta^{30}$。在空间第二坐标上定义
$$
  D(t,x)=\int C(t,x,x_2)\eta(\rho x_2)\,dx_2,\qquad
  D_0(t,x)=\int C_0(t,x,x_2)\eta(\rho x_2)\,dx_2 .
$$
它们满足该页 (1)，因为两项余谱支持在投影至 $(\omega,k_1)$ 后仍避开指定开集，且 (5) 给 $\|D_0\|_\infty\le C_A \rho^{-1}\lambda$。这一步没有单独在 $k_2=0$ 上限制未涂抹的频域分布。

取该页 $B=45$ 所定的 $j$。看
$$
        I=\int C(t,\mathbf x)\eta_j(\epsilon_0 t)
                        \eta(\rho x_1)\eta(\rho x_2)\,dt\,d^2\mathbf x .
$$
若两个空间乘子同时取一，(4) 给 $\epsilon_0^{-1}s^2\|\Psi\|^2\int\eta_j\ge c\delta^{39}$。由于 $\eta(0)=1$ 且偶，补回空间乘子的误差至多
$$
      C_A\rho^2\int (1+|t|)^4|\eta_j(\epsilon_0 t)|\,dt
                  \le C_A'\rho^2\epsilon_0^{-5}=O(\delta^{55}).
$$
这里先使用了**整个**交换子的锥支撑。故充分小 $\delta$ 时 $|I|\ge c'\delta^{39}$。与[波方程上界 (2)](propagate.md)合并，得到
$$
           c'\delta^{39}\le
              C e^{C\delta^{-2}\log^2(e/\delta)}\lambda
                             +C\delta^{45} .
$$
吸收最后一项后平方即得 (1) 的法向部分，较大 $\delta$ 用测度单调。证明中的新尺度 $s$ 只损失幂次谱权，使交换子锥宽 $a s$ 正好满足定量传播的要求。

[守恒的带间等式](edge.md#频谱矛盾)将 $H J^0\Omega$ 写成两个 $P_i J^i\Omega$ 的带符号组合。在任一远离零的有限能带除以 $H$，由 $|\mathbf P|\le H$ 和空间对称，法向谱权至多为单个切向谱权的四倍。零能没有原子，由 $C_\parallel(u)\le C u^{-4}$ 即得。于是切向同样有 (1)。在下界中取 $\delta=\min(1,u^{-1/3}\log^{2/3}(eu))$，上界保留一个单位的正传播再付谱底，即得 (2)。

## 格点读数的次序

[实际单键正谱](rate.md#逐距离及谱权)写作 $\lambda_b$，$m=m_{\rm ax}(b)$。给定 $A$ 及**固定**的 $0<\delta\le1$，对所有充分大的 $R$，
$$
       Rm\le A\quad\Longrightarrow\quad
       R^4\lambda_b([2m,2m+\delta/R])
                            \ge c e^{-C\delta^{-2}\log^2(e/\delta)} .
$$
若失败取坏列 $R m\to\mu$，按[点流能带紧性](band.md)取正谱的模糊极限。在开区间 $(2\mu-\delta/4,2\mu+3\delta/4)$ 使用 (1) 的半宽窗，下界传回原格，因原格 $2m$ 以下无谱。这里 $c,C$ 可与 $\delta$ 无关，但 $R$ 的起点仍可依赖 $\delta$。故 (2) 是先取格距极限再放大距离的定量式，未将该余项直接推广到任意随 $R$ 增长的距离列。

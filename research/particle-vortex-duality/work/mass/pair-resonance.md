# 站线在两倍矢量处重合时的三枚极点

**研究推导，待复核。** 接[双矢量阈值以下的离散性](pair-spectrum.md#结论)及[静止壳常数](pair-vertex.md#结论)。本页固定 $\mu=\sqrt{8\kappa}=2$，即 $\kappa=1/2$。记 $m=m_J$，$e$ 为充分小的物理电荷。时间及两次极限次序同前。

## 结论

全中性点词空间的共轭偶部，在 $0<M<2m$ 按重数计恰有三份质量。其中一份满足
$$
      \boxed{\quad
      2m-M=\frac{e^2}{16\pi}
         \left(2\log(1/e)-\log\log(1/e)+O(1)\right).
                  \quad}                                          \tag{1}
$$
其余两份满足
$$
        \boxed{\quad
            \log\frac1{2m-M}=\frac{16\pi}{e^2}+O(1).
                \quad}                                            \tag{2}
$$
未假设单独的径向场在 $\mu=2$ 时预先存在孤立壳。写成 (1) 时 $2m$ 也可换成二，但在 (2) 中必须使用真实质量。

## 保留站槽的四维方程

按[双线的对数项](pair-log.md#阈值处的秩三项)，令 $z$ 表总能量，$\delta=2m-z$，$u=\log(1/\delta)$，$v=1/u$。只取 $\delta$ 充分小；其余低能紧段在充分弱电荷时没有谱，见[中性谱](neutral-spectrum.md#结论)。沿用
$$
           W=u U_e V_e^\mathsf T+R,\qquad
         A=(I-R B_{pp})^{-1},\qquad
            h=H_+(0,i d z)-B_{++}.
$$
其中 $B$ 是[去掉相对权后的真实基本核](pair-coordinate.md#真实偶探针的共同分母)，$p$ 标记双键槽。定义
$$
 \begin{split}
    h_r&=h-B_{+p}A R B_{p+},\\
    c^\mathsf T&=B_{+p}A U_e,\qquad
    g=V_e^\mathsf T (I-B_{pp} R)^{-1} B_{p+},\\
    K&=V_e^\mathsf T B_{pp} A U_e .
 \end{split}
$$
则分母约为以下四阶行列式，指两者在 $v>0$ 的零点及重数相同，
$$
                  \det\begin{pmatrix}
                        h_r&-c^\mathsf T\\
                        -g&v I_{\mathcal T}-K
                       \end{pmatrix}.                             \tag{3}
$$
从原分母取站分量 $x$、双键分量 $y$，加变量 $a=u V_e^\mathsf T(B_{p+}x+B_{pp}y)$。双键方程解得 $y=A(R B_{p+}x+U_e a)$，代回即得。按[有限截断的消元](pair-log.md#在阈值附近消去站槽)，在任一固定正 $v$ 附近可先留同一有限相对坐标盒，再比较有限矩阵，故也保持零点阶数。

置
$$
         a_d=4d^2/\beta_d,\qquad b_d=d^2/(4\pi\beta_d),
                \qquad \beta_d=b(2d)b(-2d).
$$
由[共振的四个端值 (2)](pair-vertex.md#结论)及 $m-1=O(e^2)$，
$$
 \begin{split}
   h_r&=a_d\delta+O(\delta^2+e^2),\\
   \|c\|+\|g\|&\le C e,\qquad
   c^\mathsf T g=b_d e^2+O(e^2\delta+e^4),\\
   \|c_{\mathcal T_0}\|+\|g_{\mathcal T_0}\|&\le C(e\delta+e^3),\\
   K&=O(e^2),\qquad
   K_{\mathcal T_0,\mathcal T_0}
             =\frac{e^2}{16\pi}I_2+O(e^2\delta+e^4).
 \end{split}                                                       \tag{4}
$$
这里 $\mathcal T_0$ 是无迹方向。$B$ 块在 $z$ 的固定邻域解析且有[原块阶数](pair-coordinate.md#要保持的费用)。$R$ 不一定对 $z$ 有一致导数，但由[阈值展开](pair-log.md#证明对数展开)，对 $u$ 求导给 $O(\sqrt\delta)$。因此
$$
   \partial_u h_r=-a_d\delta+O(\delta^2+e^2\delta+e^2\sqrt\delta),
   \quad
   \|\partial_u c\|+\|\partial_u g\|
        \le C(e\delta+e^3\sqrt\delta),\qquad
   \partial_u K=O(e^2\delta+e^4\sqrt\delta).
                                                                    \tag{5}
$$

## 先出现的一份

取 $u_0$ 足够大、$\epsilon_0>0$ 足够小。在
$u_0\le u\le\epsilon_0/e^2$ 时，$I-uK$ 可逆，读 (3) 的标量补
$$
 \begin{split}
 f(u)&=h_r-u c^\mathsf T(I-uK)^{-1}g\\
     &=a_d\delta-b_d e^2 u
                    +O(\delta^2+e^2+e^2u(\delta+ue^2)).
 \end{split}                                                       \tag{6}
$$
在此范围任一零点都满足 $\delta\asymp e^2 u$，按 $u_0,\epsilon_0$ 的选取将各误差吸收到两正量的一个小比例即可。该条件限制 $u$ 在一段 $2\log(1/e)-\log\log(1/e)+O(1)$ 中。在这整个区间，(5) 代入第一行求导得
$$
                       f'(u)=-a_d\delta-b_d e^2+o(e^2)<0 .
$$
故按重数计至多一个零点。由 (6) 和 $b_d/a_d=1/(16\pi)$，这样的零点必满足 (1)。

## 余下两份

在 $0<v\le e^2/\epsilon_0$ 取 $s=v/e^2$。则 (4) 的所有显含 $\delta$ 的误差比电荷的任意固定幂小，在 $\delta=0$ 的各块极限上其余量亦如此，关于 $s$ 取至多两次导数仍成立。由[阈值处的平坦余项](pair-log.md#阈值处的秩三项)即可，所有常数对 $s\in[0,1/\epsilon_0]$ 一致。

把 (3) 中站槽和迹方向 $s_*=I_2/\sqrt2$ 合成左上二阶块。其行列式为 $-b_d e^2+O(e^4)$，因为两个对角元都是 $O(e^2)$，无迹投影的两个非对角向量仅为 $O(e^3)$。其逆的对角元为 $O(1)$，非对角元为 $O(1/e)$，估计对两次 $s$ 导数仍成立。无迹方向接到该块的两种耦合为 $O(e^3)$ 和 $O(e^2)$，故消去此块仅给无迹块加 $O(e^4)$。最后的二阶补除以 $e^2$ 为
$$
                   (s-1/(16\pi))I_2+O(e^2)
                                     \qquad\text{于 } C^2 .
$$
实行列式二阶导数趋二，故实根按重数至多两个，且都在 $s=1/(16\pi)+O(e^2)$，等价于 (2)。由[阈下总重数下界三](pair-spectrum.md#结论)，以上两段都必须取满，得 (1)–(2)。

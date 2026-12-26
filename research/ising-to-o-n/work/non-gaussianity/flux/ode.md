# 把角速度拉回标准高斯的收缩流

**研究推导，待复核。** 取[整色割](../nullcone/local.md#定量的有限区域条件)或[双报告](extra.md)。固定局部边长 $L$，$A=L^2$，给定外界 $\sigma$、报告系数及 $-1\le t\le0$ 后，实际记录是 $Y=X+\xi$，信号 $X$ 有界，$\xi$ 是独立标准高斯。以下不引入其它外场。记 $p$ 为 $Y$ 的条件律。$J$ 同时作用在各份报告的同一内部平面。用
$$
    Y_u=\sqrt u\,X+\xi,\qquad 0\le u\le1
$$
的边缘律 $p_u$，相应信号的后验均值和协方差分别记为 $m_u(y),C_u(y)$。我们只指定边缘律，随后另构造一份同时实现这些边缘的流。

## 反向输运

从独立标准高斯 $z$ 出发，定义
$$
        F_0(z)=z,\qquad \partial_u F_u(z)=
                           \frac{m_u(F_u(z))}{2\sqrt u},
                   \qquad D_u=D_z F_u(z).
$$
固定 $L$ 时右边被 $C L/\sqrt u$ 控制，空间导数等于 $C_u/2$，一致有界。故从零出发的解和每两个时刻间的逆都存在，关于空间光滑。$F_u(z)$ 恰有 $p_u$ 律。事实上用任意光滑紧支测试，$p_u$ 的变分就是沿上式向量场的弱导数，由 $Y_u$ 直接求导即可。用逆流传递测试得到唯一性。又
$$
         \partial_u D_u=\tfrac12 C_u(F_u)D_u,\qquad
                 \|D_v D_u^{-1}\|_{\rm op}\le1\quad(0\le v\le u)
$$
由后验协方差半正定。记 $T=F_1^{-1}$。

对固定 $\sigma$ 和任意允许的报告系数都有
$$
   \boxed{\quad
      \int |(D_yT)Jy-JT(y)|^2\,p(dy)\lesssim L\log^2(2L).
     \quad}                                                         \tag{1}
$$
这给整个角向量在收缩方向的误差平方。下文会说明为什么不能直接据此控制正向输回的速度差。

写
$$
       r_u(y)=Jm_u(y)-\sqrt u\,C_u(y)Jy.
$$
对两层真自旋给定外界后的负对数角导数 $S$，有
$$
      \mathbb E_\sigma S^2\lesssim L\log(2L),\qquad
      r_u(Y_u)=\operatorname{Cov}(X,S\mid Y_u,\sigma).
$$
第一步可在给定外界后直接作[两面旋转延拓](../nullcone/speed.md#角度得分)，将两层的转动继续至盒内，给定外界后真得分方差等于负二阶导数均值，至多是转速的边能量乘 $\beta$。然后投影回这两层。第二步按[旋转分部](commute.md#向量误差)先得
$\mathbb E[S\mid Y_u,\sigma]=-\sqrt u\,(JY_u)\cdot m_u$，再关于记录求导。故由[观测强度鞅](heat.md)，
$$
          \int_0^1 \mathbb E_\sigma|r_u(F_u)|^2\,du
                                 \le C L\log(2L).
$$
此处只对各自时刻的边缘作平均，不把流误作原先的观测鞅。

令 $w_u=JF_u-D_uJz$。微分上式得到
$$
      w_0=0,\qquad
      \partial_u w_u=\tfrac12 C_u(F_u) w_u+
                                  \frac{r_u(F_u)}{2\sqrt u}.
$$

从而
$$
      (D_yT)Jy-JT(y)
          =\int_0^1 D_u^{-1}\frac{r_u(F_u)}{2\sqrt u}\,du,
                   \qquad y=F_1(z).
$$
在 $u\ge L^{-6}$ 用反向收缩和 Cauchy，平方平均至多 $C L\log^2(2L)$。小 $u$ 上按条件协方差和 $|X|\le CL$，每时刻 $\mathbb E_\sigma|r_u|^2\le C L^3\log(2L)$，对 $u^{-1/2}$ 直接积分即可。证明了 (1)。

## 角速度的阻碍方向

取[速度变分](../nullcone/speed.md#结论)中的测试 $f$。因标准高斯在转动下不变，
$$
         \int Jy\cdot\nabla f\,dp
             =\mathbb E_z[(JF_1-D_1Jz)\cdot\nabla f(F_1)].
$$
设 $P_K$ 是 $D_1$ 的大于 $K$ 的**左**奇异方向投影，$K\ge 2$，$W=JF_1-D_1Jz$。由 (1)
$$
       T(p)\le C K^2 L\log^2(2L)+
                             2\mathbb E_z |P_K W|^2 .                \tag{2}
$$
这里 $T(p)$ 按出处指速度平方，与上面的逆函数 $T$ 以自变量区分。特别若固定某个 $0<a<1/2$ 取 $K=L^a$，则前一项比 $A$ 小一个幂。

有一个关于维数的界
$$
        \mathbb E_z\operatorname{rank} P_K
                    \lesssim A/\log^2 K .                           \tag{3}
$$
确实 $D_u$ 的各奇异值不减，且各对数的导数在几乎每处等于 $C_u(F_u)/2$ 在某组正交单位左奇异向量上的二次型。

这是对 $\partial_u(D_uD_u^{\mathsf T})=(C_uD_uD_u^{\mathsf T}+D_uD_u^{\mathsf T}C_u)/2$ 作特征值微分，在重根子空间先对微分矩阵的压缩取本征基即可。故由 Cauchy，
$$
    \mathbb E_z\sum_i\log^2 s_i(D_1)
       \le\frac14\int_0^1\mathbb E_\sigma\|C_u\|_{\rm HS}^2\,du
       \le\frac14\mathbb E_\sigma |X|^2 .
$$
最后一步对 $X$ 的后验均值用鞅等距。此式给 (3)。单凭 (3) 尚不能估计 (2) 末项，因为伸长量可能与方向相关，而且没有用秩控制该投影的平方。

## 逆矩阵沿真实流的空间压缩

若用[逐块精度表](block.md)，令 $A_u=D_u^{-1}$，并沿**同一条** $F_u$ 解矩阵方程
$$
       \dot B_u=-\tfrac12 B_u C^{[r],0}(u,F_u),\qquad B_0=I.
$$
$B_1$ 是按 $r$ 方分块的收缩，且包括精度表、外界与 $z$ 的平均有
$$
       \boxed{\qquad
          \mathbb E\|A_1-B_1\|_{\rm HS}^2
                    \lesssim A\,r^{-1/5}\log^8(2L).
         \qquad}                                                     \tag{4}
$$
确实 $A_u$ 的同一方程用全协方差 $C_u(F_u)$。两式作差，用右乘的收缩演化，
$$
          \|A_1-B_1\|_{\rm HS}
            \le \tfrac12\int_0^1
                 \|C_u(F_u)-C^{[r],0}(u,F_u)\|_{\rm HS}\,du .
$$

$u$ 在 $[L^{-6},1]$ 时先用 Minkowski 再按[协方差替换 (1)](block.md#结论)取二次矩，$u^{-1}$ 的积分只损失一个对数。其余时段两个矩阵的 Hilbert–Schmidt 范数均至多 $C A$，于是得到 (4)。这是沿真实曲线评估各个小方矩阵，尚未将轨道本身替换成从每块末点单独出发的轨道。

仅对轨道的位置另有下式。给定 $Y=F_1$，在各 $r$ 方仅用自身真空后验均值作向量场，合记为 $m_u^0$，沿 $\dot G_u=m_u^0(G_u)/(2\sqrt u)$ 从 $G_1=Y$ 反向解，则
$$
          \mathbb E |F_0-G_0|^2\lesssim \frac A r\log^4(2L).
                                                                    \tag{5}
$$
因为真空向量场单调，反向有
$$
     |F_0-G_0|\le
          \int_0^1 |m_u(F_u)-m_u^0(F_u)|\,\frac{du}{2\sqrt u}.
$$
在任一块 $D$，给原来两层信号先加标签 $U=(\sigma,X_{D^c})$。当前全部资料中关于 $D$ 的条件均值给出的平方预测，至多是同时给本块观测和 $U$ 的平方预测，因外块新噪声独立。相对只给本块观测的增量积分至多 $2I(X_D;U\mid\lambda)$，按[额外标签的熵差 (2)](block.md#比较两种信息)。每块至多 $C r\log^3(2r)$。求和，在 $[L^{-6},1]$ 用 Cauchy、其余直接积分即得 (5)。

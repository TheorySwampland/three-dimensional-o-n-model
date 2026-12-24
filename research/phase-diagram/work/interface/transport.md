# 一枚场标记和中点上的单位流

**研究推导，待复核。** 先取任意有限连通零场 XY 图，实际普通边强 $J_e>0$。沿用[分段热流](bridge.md)的对称 Bessel 单份权，在本页直接取半强度
$$
 A_b=[z^b]\exp\left[\sum_{e=(i,j)}
                    \tfrac{J_e}4(z_i/z_j+z_j/z_i)\right],\qquad
 Z=\sum_b A_b^2 ,\qquad G(q)=\langle E_q\rangle .
$$
$b$ 的总和为零，$E_q=e^{\mathrm i q\cdot\theta}$。取普通边散度矩阵 $D$。条件于 $Dn=b$ 的一份赋值权为 $\prod_e I_{|n_e|}(J_e/2)$，其归一化均值、协方差记为 $v(b),C(b)$。特别 $Dv(b)=b$、$DC(b)=0$。下面区别给定 $b$ 后的平均流与原图随机整数流，后者按 $J$ 而非 $J/2$ 取。

## 一次抽取两个位置

给定有限非负表 $f_i$，不全为零。令 $M_f=\sum_i f_i e^{\mathrm i\theta_i}$、$S=\langle |M_f|^2\rangle$。将[正场展开](field.md)的 $u_i$ 取为 $f_i$，条件于 $B=1$。则[加荷记录](packet.md) $z$ 的总和为一，律与位置核分别是
$$
    Q(z)=\frac{\big(\sum_i f_i A_{z-\delta_i}\big)^2}{ZS},\qquad
    p_i(z)=\frac{f_i A_{z-\delta_i}}{\sum_j f_j A_{z-\delta_j}} .
$$
每次赋值只在一点有一枚场重数，故 [Markov 核 (1)](field.md#记号与结论) 的每行均为 $p$。写
$$
      v_i(z)=v(z-\delta_i),\qquad
      F_i(z)=\sum_j p_j(z)v_j(z)-v_i(z).
$$
则 $DF_i=\delta_i-p$。条件于 $z$ 取两个独立位置 $i,j$，$F_i-F_j=v_j-v_i$ 是从 $i$ 到 $j$ 的单位流。也可先按 $f_i f_jG(\delta_i-\delta_j)/S$ 取这两个点，再按下述中点记录取流。这一顺序由联合密度 $f_i f_j A_{z-\delta_i}A_{z-\delta_j}/(ZS)$ 直接得到。

## 中点流的协方差恒等式

取任意中性荷 $q$。用概率
$$
   P(b)=A_b^2/Z,\qquad Q_q(b)=A_b A_{b-q}/[ZG(q)] .
$$
$Q_q$ 是[原中点测度](bridge.md#两个中点记录)除以总质量。令 $X$ 按完整边强 $J$ 的 Bessel 整数流取样，条件是 $DX=q$，相应期望记为 $\mathbb E_q$。置
$$
           V_q(b)=v(b)-v(b-q),\qquad D V_q=q .
$$
对 $q=\delta_i-\delta_j$，以 $b=z-\delta_j$ 可知这就是上一节的 $v_j-v_i$。有
$$
 \boxed{\quad
  \mathbb E_{Q_q}[V_qV_q^{\mathsf T}]
          +2\left(\mathbb E_{Q_q} C-\mathbb E_P C\right)
       = \mathbb E_q[XX^{\mathsf T}]-\mathbb E_0[XX^{\mathsf T}].
 \quad}                                                             \tag{1}
$$
取 $d_e=\delta_i-\delta_j$ 对应边 $e=(i,j)$，并写
$$
     \partial_p\log G(q)
      = \frac{G(q+p)+G(q-p)}{2G(q)}-G(p).
$$
此处 $\partial_p$ 指给 $\cos(p\cdot\theta)$ 加系数后在零处的导数。则
$$
 \boxed{\quad
     \mathbb E_{Q_q} V_{q,e}^2+
           2(\mathbb E_{Q_q} C_{ee}-\mathbb E_P C_{ee})
       =J_e\,\partial_{d_e}\log G(q)
                 +\tfrac12 J_e^2\,\partial_{2d_e}\log G(q).
 \quad}                                                             \tag{2}
$$
两项导数非负。若能另证 $\mathbb E_{Q_q}C_{ee}\ge\mathbb E_P C_{ee}$，就能直接用两个谐波的升温响应控制这张未加卷积的流的能量。下面还给出这个符号的一种等价形式。本文没有证明该符号。

给出 (1) 的证明。先按 $Q_q$ 取 $b$，分别按 $b,b-q$ 作两份条件独立赋值 $n,n'$，则 $X=n-n'$ 正是完整强度的条件流。确实按每条边相减，Bessel 权卷积恰好恢复原强度，总约束只有散度为 $q$。因此
$$
  \mathbb E_q[XX^{\mathsf T}]
       =\mathbb E_{Q_q}[V_qV_q^{\mathsf T}+C(b)+C(b-q)].
$$
$b\mapsto q-b$ 保持 $Q_q$，且 $C$ 偶，故两个协方差项的平均相同。减去 $q=0$ 的公式得 (1)。沿第 $e$ 条边的 Fourier 偏移对原带荷配分求负二阶导数再除以带荷配分，得到
$$
   \mathbb E_q X_e^2=J_e\frac{G(q+d_e)+G(q-d_e)}{2G(q)}
             +\frac{J_e^2}{2}\left[
                    \frac{G(q+2d_e)+G(q-2d_e)}{2G(q)}-1\right].
$$
因一阶偏移给出 $-J_e\sin(\theta_i-\theta_j)$，平方后用二次谐波。再减去 $q=0$ 即为 (2)。

## 与角偏移后的亲和度

令普通边赋值按 $e^{\mathrm i s\ell\cdot n}$ 乘相位，$\ell$ 为实边表。相应半强度系数记为 $A_b(s)$，$P_s(b)=|A_b(s)|^2/\sum_{b'}|A_{b'}(s)|^2$。原点附近有二阶展开
$$
  \log\frac{\mathsf A(P_s,P_s+q)}{G(q)}
   =-s^2\ell^{\mathsf T}\left(\mathbb E_{Q_q}C-
                                    \mathbb E_P C\right)\ell
                   +o(s^2),                                        \tag{3}
$$
其中 $P_s+q$ 指平移像，$\mathsf A$ 为 Hellinger 亲和度。的确
$$
     |A_b(s)|/A_b=1-\tfrac12s^2\ell^{\mathsf T}C(b)\ell+o_b(s^2)
$$
是条件特征函数的模。亏损除以 $s^2$ 至多为 $\mathbb E_b|\ell\cdot n|^2/2$，用特征函数实部即可。该界关于 $P,Q_q$ 可积，因 $A_b,A_{b-q}$ 有界，单份各边 Bessel 权有所有矩。分别对亲和度分子和分母逐项展开即证 (3)。

因此 (2) 的所需符号是对第 $e$ 条边偏移时，净次数平移亲和度在零处的二阶项非正。对任意 $\ell$ 都如此则等价于 (1) 中的协方差差为半正定。已知对有偏角图的**真实自旋矩的模**，无偏角最大，见[双角比较](exit.md#给定停时记录)。真实矩的模至多为 $\mathsf A(P_s,P_s+q)$，因为角系数一般为复数，两个上界的方向不允许直接互推。若 $\ell$ 为梯度，$\ell\cdot n$ 在每个给定 $b$ 后确定，(3) 的二阶项为零，此时两边确有等号。

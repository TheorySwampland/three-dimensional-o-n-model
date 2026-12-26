# 用热迹支付两段之间的磁矩平方和

**原格定理，研究推导待复核。** 固定三维最近邻铁磁 XY，$\beta>0$，周期横截面大小在 $n$ 与 $2n$ 之间，时间周期 $n$ 是八的倍数，$n\ge32$。齐次纵场 $h\ge0$，体积 $V$。记
$$
    X_i=\cos\theta_i,\quad Y_i=\sin\theta_i,\quad
    K_h(i,j)=\langle Y_iY_j\rangle_h,\quad \chi_h=\sum_jK_h(i,j),
    \qquad m_h=\langle X_i\rangle_h=h\chi_h.
$$
此处磁化与磁化率均为**这一只环面**的量。取两段 $B,C$，时间方向分别为 $[0,n/4]$ 和 $[n/2,3n/4]$，每段保留全部横截面。以 $I(B:C)$ 表两段完整自旋的经典互信息。写 $H_h(g)$ 为同一横截面和同一磁场在时间 $g$ 的归一化热迹对数，$A_g$ 为边长 $g$ 的[零场立方压强余项](field.md)。则
$$
 \boxed{\quad
    \sum_{i\in B,\ j\in C}K_h(i,j)^2
        \le 3\chi_h^2 I(B:C)
        \le 3\chi_h^2[2H_h(n/4)-H_h(n)]
        \le C_0\chi_h^2 A_{n/4}.
       \quad}                                                       \tag{1}
$$
中间两段可换成任意子集，此时先对互信息用数据处理。证明不假设斜面对角反射正性在周期盒上成立。

## 横向测试

任意实表 $v$ 有
$$
                  \log E_h e^{v\cdot Y}\le\tfrac12\chi_h |v|_2^2 .
                                                                    \tag{2}
$$
逐点将场向量对齐只会增加配分，这是 Fourier 展开中取绝对值。取 $d_i=\sqrt{h^2+v_i^2}-h$，所得压强增量沿 $h+t d$、$0\le t\le1$ 积分。由[纵横比较](../../lee/partner.md#两次独立配对)和[横向核单调](../../lee/response.md#正场与分离源)，纵向连通二点在整段逐项至多为 $K_h$。因 $d\ge0$、$K_h$ 行和为 $\chi_h$，得到
$$
 m_h\sum_i d_i+\tfrac12 d^\mathsf T K_h d
       \le\frac{\chi_h}2\sum_i(2h d_i+d_i^2).
$$
这就是 (2)。

令 $b=Y_B/\sqrt{\chi_h}$，$c=Y_C/\sqrt{\chi_h}$ 和 $T=E_h bc^\mathsf T$，于是 $\|T\|\le1$。对边缘乘积律 $\nu$ 和 $0\le t<1$，由 (2) 和独立标准高斯 $Z$，
$$
 E_\nu e^{t b^\mathsf T T c}
 \le E_c e^{t^2\|Tc\|^2/2}
 = E_{Z,c} e^{tZ^\mathsf T T c}
 \le E_Z e^{t^2\|T^\mathsf T Z\|^2/2}
 = \det(I-t^2 T T^\mathsf T)^{-1/2}.
$$
取 $t=1/2$，最右对数至多 $\|T\|_{\rm HS}^2/6$，因为每个平方奇异值在 $[0,1]$ 内。原联合律上 $t b^\mathsf T T c$ 的期望即 $t\|T\|_{\rm HS}^2$。用相对熵变分公式得 (1) 第一步。

## 段的两端

以 $P$ 表未归一化转移，$g=n/4$。将 $B$ 的内部转移权写作 $p_B$，即沿该段的 $g$ 个一步核之积，下标 $C$ 同理。任一相邻两段端点 $x,y$ 间的空隙核为 $P^g(x,y)$，有
$$
       P^g(x,y)\le f(x)f(y),\qquad f(x)=\sqrt{P^g(x,x)} .
$$
故联合密度被乘积权
$$
  p_B f(x_{B,-})f(x_{B,+})\;p_C f(x_{C,-})f(x_{C,+})
                         / \operatorname{Tr}P^n
$$
上盖。每段相应因子的总质量是
$\langle f,P^g f\rangle\le\|P\|^g\operatorname{Tr}P^g$。取归一化的乘积参考，联合密度与参考密度之比至多为 $\exp[2H_h(g)-H_h(n)]$。互信息不超过相对这一参考的相对熵，得到 (1) 的第二步。这是[两层信息](../../continuity/overlap.md#整层信息与相对角信息)的带厚度版本。还可直接取更一般的段长，只须保留不短于选定 $g$ 的间隙。

最后由逐方向正转移单调性，$H_h(g)\le g(V/n)[p_g(h)-p(h)]\lesssim\Pi_g(h)$，其中 $p_g$ 取立方体，$p$ 为体压强。用[正场反射缝 (1)](field.md)即得末步。

## 用场读零场

在同一环面和同一对段上，令 $q=V h m_h$。则
$$
 \boxed{\quad
   \sum_{i\in B,\ j\in C} K_0(i,j)^2
      \le C_0 A_{n/4}\chi_h^2+q\chi_0\chi_h .
       \quad}                                                       \tag{3}
$$
事实上 $2K_0(i,j)$ 是零场点积，由 Ginibre 增场后只增。纵向连通二点至多横向核，所以 $2K_0\le m_h^2+2K_h$。因此 $K_0^2-K_h^2\le m_h^2 K_0$，求和用 $V m_h^2=q\chi_h$ 即得。不需全格磁化的上界。若 $q\lesssim A_{n/4}$ 而 $\chi_h=o(\chi_0)$，(3) 的右端就是 $o(A_{n/4}\chi_0^2)$，后一个响应衰减尚非一般结论。

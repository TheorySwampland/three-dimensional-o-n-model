# 以常向量的预解式去掉大投影尾项

**研究推导，待复核。** 沿用[坐标截取](clip.md)的好组 $q$、原报告的后验协方差 $C$、投影 $v$、总体平均 $\mathbb E_*$ 及面磁化率 $\chi_L$。在[光滑分组](smooth.md)取 $D=160$。以下用 $L^{-1}\le\alpha\le1$，在每一组的实向量场上写
$$
     H_q=-\Delta-\nabla\log q\cdot\nabla,\qquad
     Q_q=H_q I-\nabla^2\log q .
$$
取[散度与旋度平方](green.md#一个实向量场的比较)的闭二次型，即 $Q_q$ 的非负实现。定义
$$
       b=\alpha(Q_q+\alpha)^{-1}v,\qquad
       h=(Q_q+\alpha)^{-1}\mathbf1,
$$
其中 $\mathbf1$ 是各实坐标都取一的向量。令 $h_i^+=\max(h_i,0)$，$h_i^-=\max(-h_i,0)$，$u_i=|b_i|$。

## 有号条件

只用一项
$$
 \begin{aligned}
      R_L={}&\mathbb E_*\sum_{ij}
         C_{ij}\big[h_i^+\operatorname{sgn}(b_i)b_j-h_i u_j\big]\\
            &-\mathbb E_* \sum_i
                   \big[\nabla h_i^-\cdot\nabla u_i+(1+\alpha)h_i^-u_i\big].
 \end{aligned}
$$
这里仍用未分组的 $C$，没有 $v$ 的任何坐标高尾。则
$$
 \boxed{\quad
   A^{-1}\mathbb E_*|v|^2
      \lesssim\sqrt{\log(2L)}
           \left[\sqrt{\frac{\log(2L)}{\alpha L}}
                  +\sqrt{\alpha\chi_L}
                  +\frac{(R_L)_+}{A}\right]+L^{-10}.
   \quad}                                                          \tag{1}
$$

特别在 $\chi_L\lesssim L^{1-\eta}$、$0<\eta<1$ 时，取 $\alpha=L^{-1+\eta/2}$。若 $R_L$ 有任意严格小于面积的幂上界 $(R_L)_+\lesssim A L^{-\delta}$，$\delta>0$，就得到体增压的严格幂改进，仍按[分组判据](../nullcone/group.md#结论)。可以按割参数 $-1\le t\le0$ 一致估计，亦可只在平均后控制 (1) 中的右端。$N=3,4$ 时[偶周期端点](../summable/strict.md#结论)已有所需的 $\chi_L$ 界。从公式可见，若 $C$ 逐元非负且 $h$ 逐分量非负，则 $R_L\le0$。一般组上未证这个条件或所需的有号上界。

## 预解式的费用

各组的对数 Hessian 范数至多 $C L^{10}$，所以向量二次型的定义域是加权 $W^{1,2}$。非负性由前引分部公式，先在光滑紧支场上用再按截断和磨光取闭包。以下预解式也可用该空间中的二次型极小值定义，从而由可数测试表取得可测版本。由 $\delta_q v=\delta_q JY$ 及投影的旋度为零，
$$
    \mathbb E_*|v-b|^2
       \le \alpha^{-1}\mathbb E_*|\delta_q JY|^2
       \lesssim \alpha^{-1}L\log(2L),\qquad
    \mathbb E_*|b|^2\le\mathbb E_*|v|^2\lesssim A .
$$
首步用非负谱上的 $(x/(x+\alpha))^2\le x/\alpha$。末步的得分界用[光滑组](smooth.md#结论)。

令 $F_0=\sum_i(Y_i-\mathbb E_qY_i)$，$f=(H_q+\alpha)^{-1}F_0$。则 $h=\nabla f$，由 $Q_q\nabla=\nabla H_q$。具体地 $f$ 有平方可积梯度，$\delta_q\nabla f=F_0-\alpha f$ 平方可积，故按[散度和旋度的截断](green.md#取旋转投影)其梯度在向量型域内，再对紧支测试微分方程即可。因而
$$
      \mathbb E_* |h|^2\le \frac{A\chi_L}{\alpha}.
                                                                    \tag{2}
$$
确实每组用 $\langle f,H_q f\rangle\le\alpha^{-1}\mathbb E_q F_0^2$ 再求和即得。

还须有不依赖分组 Poincaré 指数的四次矩。各好组的位移模至多 $C L$，所以 $\|F_0\|_4\le C L^2$。在标量方程测试 $f^3$ 得
$\|f\|_4\le\alpha^{-1}\|F_0\|_4\le C L^3$，可先截断 $f$ 再用截断的三次幂。置 $m_R=\min(|h|^2,R^2)$，$Z_R=\mathbb E_q m_R|h|^2$。在 $h$ 的方程测试 $m_R h$，由 $\nabla m_R\cdot\nabla |h|^2\ge0$ 有
$$
       \mathbb E_q m_R\|\nabla h\|_{\rm HS}^2
            \le C L^{10} Z_R+C L Z_R^{3/4}.
$$
再在标量方程测试 $m_R f$，先对 $f$ 的显式乘子截断。因 $|\nabla m_R|\le2\sqrt{m_R}\|\nabla h\|_{\rm HS}$，
$$
      Z_R\le C L^5 Z_R^{1/2}
        +C L^3 Z_R^{1/4}
              \left(C L^{10} Z_R+C L Z_R^{3/4}\right)^{1/2}.
$$
第二项用 $\||h|f\mathbf1_{\{|h|\le R\}}\|_2\le Z_R^{1/4}\|f\|_4$。于是
$$
                           \|h\|_{L^4(q)}\lesssim L^8 .              \tag{3}
$$

## 分量比较

写 $C'=I+\nabla^2\log q$。各分量满足
$$
     (H_q+1+\alpha)u_i
           \le\alpha |v_i|+\sum_j C'_{ij}\operatorname{sgn}(b_i)b_j
$$
的弱不等式。取 $\sqrt{b_i^2+\delta^2}-\delta$ 后用凸性再令 $\delta\downarrow0$ 即得。用 $h_i^+$ 测试，再把剩下的 $-h^-$ 与 $(Q_q+\alpha)u$ 的配对按二次型原样保留。由 $h$ 的方程
$$
       \mathbb E_* \|u\|_1
          \le\alpha\mathbb E_*[|h|\, |v|]+R_L+O(L^{-20}).
$$
此处误差来自把 $C'$ 换成 $C$。二者之差是分组相对密度的对数 Hessian，Hilbert–Schmidt 范数的二次均值至多 $C L^{-160}$，逐表算子范数至多 $C L^{10}$。其算子范数的四次均值至多 $C L^{-140}$。
故按 (3) 和 $b$ 的二次界用 Hölder 足够。

由 (2) 上式的第一项至多 $C A\sqrt{\alpha\chi_L}$。再用
$\mathbb E_*\|v-b\|_1\lesssim\sqrt{A\alpha^{-1}L\log(2L)}$，对
$\mathbb E_*|v|^2=\mathbb E_*[JY\cdot v]$
将 $JY$ 逐坐标截于 $C'\sqrt{\log(2L)}$，即可得 (1)。

这里比[混合散度](clip.md)少了直接涉及大投影尾的项，代价是要了解另一份常向量预解式的负部。如果直接给定所有真实振幅后解预解式，符号正关联的确给出非负性，但那时微分算子和投影都已经改变。

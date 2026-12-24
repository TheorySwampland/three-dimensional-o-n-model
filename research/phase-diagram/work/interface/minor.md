# 二部高斯行列式的两槽删除

**研究推导，待复核。** 基于[四分量行列式](../center/determinant.md)。本页先固定槽和各个 $u>0$。结论对任意实槽位势 $\lambda$ 成立。取同一底点的槽位势相同，再按原槽数、四轴外投影平均，就得到原角响应。

## 一份行列式及其投影

用二部性将 $U+\mathrm i B$ 写成
$$
    N=\begin{pmatrix}U_L&A\\-A^*&U_R\end{pmatrix},
    \qquad
    D=\det N,\qquad
    G=N^{-1}=\begin{pmatrix}X&-T\\ T^*&Y\end{pmatrix} .
$$
$A$ 的非零元为独立中心圆对称复高斯，$\mathbb E_0 |A_{ab}|^2=c_{ab}$，$a\in L,b\in R$。$U$ 的对角元为 $u_a>0$，$D>0$。$\mathbb E$ 表示按 $D^2$ 重权并归一的期望。设 $\sigma$ 为左正右负号，$\Sigma=\operatorname{diag}(\sigma)$。记
$$
   R=U^{1/2}GU^{1/2},\qquad
   \Pi=\tfrac12[I+\Sigma(2R-I)],\qquad
   m_a=u_a G_{aa},\qquad H_a(k)=\frac{u_k|G_{ak}|^2}{G_{aa}} .
$$
这里 $m$ 只指一份样本上各槽的数。由 $N+N^*=2U$ 与 $N^*=\Sigma N\Sigma$，有
$$
     G^*UG=GUG^*=\tfrac12(G+G^*),\qquad
              \Pi=\Pi^*=\Pi^2.
$$
因而 $0<m_a\le1$，$H$ 为行概率且以 $m$ 可逆。以下 $H_a\lambda=\sum_k H_a(k)\lambda_k$。逐样本角响应为
$$
    \gamma=\sum_{a,k}|R_{ak}|^2(\lambda_a-\lambda_k)^2
       =2\sum_a m_a\lambda_a(\lambda_a-H_a\lambda) .
$$
同一式可用 $\Pi$ 代替 $R$，因非对角元的模不变。

## 按实数缩放矩阵元

置 $q_{ab}=\lambda_a-\lambda_b$，将 $A_{ab}$ 换成 $e^{t q_{ab}}A_{ab}$，得到 $D(t)$。令 $\mathcal L$ 在对角参数上作用，
$$
       \mathcal L=\sum_k \sigma_k \lambda_k u_k\partial_{u_k}.
$$
有
$$
 \boxed{\quad
    \gamma=\tfrac12(\log D(t))''_{t=0}
            =2\mathcal L^2\log D
            =2\operatorname{Tr}(X W Y W^*),\qquad
                       W_{ab}=q_{ab} A_{ab}.
 \quad}                                                            \tag{1}
$$
事实上两边用对角矩阵 $\operatorname{diag}(e^{t\sigma_k\lambda_k})$ 同乘，得到
$$
 D(t)=e^{2t\sum_k\sigma_k\lambda_k}
       \det N\big((u_k e^{-2t\sigma_k\lambda_k})_k,A\big).
$$
对 $u$ 微分时 $\partial_{u_k}\log D=G_{kk}$，$\partial_{u_l} G_{kk}=-G_{kl}G_{lk}=-\sigma_k\sigma_l|G_{kl}|^2$。因此 $\mathcal L^2\log D=\gamma/2$。最后一式也可直接取槽位势的对角矩阵 $\Lambda$，用
$$
    [\Lambda,R]=-U^{1/2}G[\Lambda,N]GU^{1/2},\qquad
    [\Lambda,N]=\begin{pmatrix}0&W\\W^*&0\end{pmatrix}
$$
和 $G^*UG=\operatorname{diag}(X,Y)$ 算 Hilbert–Schmidt 范数平方。

另一种解释来自 Cauchy–Binet 展开，
$$
           D=\sum_{I\subset L,\ J\subset R,\ |I|=|J|}
              |\det A_{I,J}|^2\prod_{k\notin I\cup J}u_k .
$$
在这些项归一出的实概率下，$\gamma$ 是 $\sum_{a\in I}\lambda_a-\sum_{b\in J}\lambda_b$ 的方差的两倍。因为每个平方子式在上述实缩放下恰乘上相应指数因子。这里使用一份行列式内部的条件方差，槽和矩阵本身仍按平方权取样。

## 逐个复高斯元分部积分

上标 $-a,-ab$ 表示删掉指定槽的行列后重新计算相应量。定义
$$
       P_{ab}=D^{-ab}/D=X_{aa}Y_{bb}+|T_{ab}|^2 .
$$
则
$$
 \boxed{\quad
 \begin{aligned}
    \tfrac12\mathbb E\gamma
      &=-\sum_{a\in L,b\in R} c_{ab} q_{ab}\,
                                     \mathbb E\mathcal L P_{ab}\\
      &=\sum_{a\in L,b\in R} c_{ab} q_{ab}\,
                 \mathbb E[P_{ab}(H_a\lambda-H_b^{-a}\lambda)] .
 \end{aligned}
 \quad}                                                             \tag{2}
$$
同一行差也等于 $H_a^{-b}\lambda-H_b\lambda$。删点后不存在的位置赋零质量。

证明时先对实缩放取一次导数，
$$
   (\log D(t))'_{0}
       =2\sum_{ab} q_{ab}\Re(\bar A_{ab}T_{ab})
       =2\sum_k\sigma_k\lambda_k -2\mathcal L\log D .
$$
故 $\gamma/2=-\sum q_{ab}\Re(\bar A_{ab}\mathcal L T_{ab})$。用 Wirtinger 导数 $\partial_A$，有
$$
      \partial_{A_{ab}}\log D=\bar T_{ab},\qquad
      \partial_{A_{ab}}T_{ab}=X_{aa}Y_{bb}.
$$
因而高斯分部积分给
$$
 \begin{aligned}
   \mathbb E\Re(\bar A_{ab}\,\mathcal L T_{ab})
       &= c_{ab}\mathbb E\left[
             \mathcal L(X_{aa}Y_{bb})
                +2\Re(\bar T_{ab}\,\mathcal L T_{ab})\right]\\
       &= c_{ab}\mathbb E\mathcal L P_{ab}.
 \end{aligned}
$$
这里 $2$ 来自重权 $D^2$。固定槽时 $G$ 范数由 $1/\min u_k$ 控制，带权分部积分没有可积性问题。最后
$$
      \mathcal L\log(D^{-a}/D)
              =\mathcal L\log G_{aa}=-\sigma_a H_a\lambda .
$$
先删 $a$ 再删 $b$ 即得 (2)，交换顺序得另一种行差。按随机槽数求和时，$0\le H_i(k)\le1$ 且 $P_{ab}\le C/(u_a u_b)$。只需固定底点正场和半径下的槽数二阶矩，后者可由[原配分展开](../center/determinant.md#恢复球面偶矩)在小正参数内整体放大各强度、场得到。底点平面外投影随机时还可直接用 $c_{ab}/(u_a u_b)=2\beta_{ij}/(h_i h_j)$，固定正场后无需对半径取负矩。

## 删点前后的两个单位向量

在全部槽的 Hilbert 空间中取
$$
       v_a(k)=\frac{\sqrt{u_k}G_{ak}}{\sqrt{G_{aa}}},\qquad
       v_b^{-a}(k)=\frac{\sqrt{u_k}G^{-a}_{bk}}{\sqrt{G^{-a}_{bb}}}.
$$
二者为单位向量。$G^*UG$ 的不同半格间元为零，故 $v_a,v_b$ 正交。按 Schur 补
$$
       v_b^{-a}
         =\frac{\sqrt{G_{bb}}\,v_b-(G_{ba}/\sqrt{G_{aa}})\,v_a}
                    {\sqrt{G_{bb}+|G_{ba}|^2/G_{aa}}} .
$$
从而
$$
         1-|\langle v_a,v_b^{-a}\rangle|^2
               =\frac{G_{aa}G_{bb}}{P_{ab}}=:d_{ab}.
$$
这里的 $d_{ab}$ 是槽位的比值，不同于[场开迹的分支概率](field-switch.md)。因 $H$ 是上述单位向量的坐标模平方，得到
$$
       \|H_a-H_b^{-a}\|_{\rm TV}\le\sqrt{d_{ab}},\qquad
     |H_a\lambda-H_b^{-a}\lambda|^2
           \le 2d_{ab}\sum_k (H_a(k)+H_b^{-a}(k))(\lambda_k-c)^2
                                                                    \tag{3}
$$
对任意实 $c$。第一式可对任意坐标投影考察两个秩一投影之差，其非零特征值为 $\pm\sqrt{d_{ab}}$。第二式将两向量的各坐标模平方相减，先对两模之差及和用 Cauchy，而两模向量的平方距离至多 $2(1-\sqrt{1-d_{ab}})$。直接用此界会多一倍常数。要得到所写常数，可用每对非负数 $p,q$ 的
$$
             (p-q)^2/(p+q)=p+q-4pq/(p+q).
$$
对两概率 $p_k,q_k$ 求和，用 Cauchy 及 $\sum_k\sqrt{p_k q_k}\ge\sqrt{1-d_{ab}}$，得到 $\sum (p_k-q_k)^2/(p_k+q_k)\le2d_{ab}$，再一次 Cauchy 即证。

由此直接套入 (2) 还需要控制按 $c_{ab}P_{ab}$ 加权的行方差，不能把该权当作 $m_a$。两槽删除的式子本身没有给出这个比较。

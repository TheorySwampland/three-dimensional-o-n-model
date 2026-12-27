# 在普通圈上作固定分母的离散薄化

**研究推导，待复核。** 用[普通到访数的反向比较](counts.md)和[连续薄化的鞅办法](flow.md)。与给出完整时间的薄化相比，薄化时的形状 $a$ 仍可连续下降，但每点普通圈到访的上升阶乘分母只会**增加**。本页只针对同向单调读数。

## 余圈的条件律

固定任意有限零场球面铁磁图、$N\ge5$、$\alpha=N/2$。记每枚普通圈的无强度活动为 $z_\gamma$，即[带时间表示](thin.md#一族连续参数的条件律)中 $\Lambda_{\rm ord}$ 去掉来访时间的系数。记来访向量为 $k(\gamma)$。令 $\rho_{a,A}$ 为各重数 $u_\gamma$ 的概率律，归一化常数为 $Z(a,A)$，
$$
    \rho_{a,A}(u)=\frac1{Z(a,A)}
        \prod_\gamma\frac{(a z_\gamma)^{u_\gamma}}{u_\gamma!}
        \prod_i\frac1{(A_i)_{m_i}},\qquad
               m_i=\sum_\gamma k_i(\gamma)u_\gamma .
                                                                    \tag{1}
$$
取 $2\le a\le\alpha$ 及 $A_i\in\alpha+\mathbb Z_{\ge0}$。令 $\lambda_{a,A}(\gamma)=E_{a,A}u_\gamma$。从 $\rho_{\alpha,\alpha\mathbf1}$ 出发，每圈独立取 $[0,\alpha]$ 上均匀标记。时间 $t$ 给出标记不超过 $t$ 的全部普通圈和标记，所给到访表记为 $M_t$。余圈条件律是 (1)，其中
$$
                a=\alpha-t,\qquad A_i=\alpha+M_{t,i} .
$$
这只用独立标记和上升阶乘的乘法。整个过程不抽取停留时间，时刻 $T=\alpha-2$ 给出的有效信息就是[互补到访表](counts.md)中的 $M$。

将落在最后一个单位区间的圈归入 $P$。给定当前 $(a,A)$、余圈和 $P$ 归属，以 $j_i$ 表示归入 $P$ 的来访次数。独立逐点抽取
$$
             X_i\sim\operatorname{Beta}
                      (1+j_i,\ A_i-1+m_i-j_i).
$$
这就是原平面平方长度在该次给定下的分布，$A_i-1$ 中仍有未指定到访的互补零步时间的原始参数。记 $F(a,A)$ 为在上述余圈和着色及 Beta 分配平均后的 $f(X)$ 期望，$f$ 有界。故沿过程有 $E[f\mid\mathcal F_t]=F(a,A)$。

## 只需要到访向量的线性统计

对实单圈测试 $b(k)$ 写
$$
       L_b=\sum_\gamma u_\gamma b(k(\gamma)),\qquad
       D(b)=\sum_\gamma\lambda_{a,A}(\gamma)b(k(\gamma))^2 ,
$$
并取 $\chi(a,A)=\sup_b\operatorname{Var}_{a,A} L_b/D(b)$，可先对有限支撑取上确界。若 $\chi(a,A)\le B(a)$ 在上述范围一致成立，则对原图上任意只读 $X$ 的同向单调平方可积函数，
$$
 \boxed{\quad
     \operatorname{Var} f(X)
      \le (1-1/\alpha)\exp\left(\int_2^\alpha B(a)\frac{da}{a}\right)
                       E[(f(X)-f(Y))^2] ,
         \quad}                                                    \tag{2}
$$
其中 $Y$ 为原自旋上任一正交平面的平方长度。只用到 (1) 在原图相同边权下的整数上移，不用任意半径或更强的边。

写 $V(t)=E\operatorname{Var}(f\mid\mathcal F_t)$ 和
$$
                b_*(k)=F(a,A+k)-F(a,A).
$$
给定过去，余圈各将在长度 $a$ 的剩余区间均匀报告，故
$$
                    -V'(t)=E[D(b_*)/a].                            \tag{3}
$$
这里普通圈总数及总步数有任意固定阶矩，由在原图中将 $J$ 乘任意固定正数的有限配分支配。$F(a,A)$ 关于 $a$ 在 $[2,\alpha]$ 光滑，因为指定 $P$ 标记后仅余的非 $P$ 圈乘 $a-1$，可逐项微分。于是路径在跳跃间有有限变差，平方变差只计跳跃；用有界鞅平方变差的期望或逐个指定跳跃即得 (3)。

从非 $P$ 余圈指定一枚 $\gamma$，其余的律是 $\rho_{a,A+k(\gamma)}$，Beta 分配正好也把 $A$ 换成 $A+k(\gamma)$。故写 $L_b^-$ 为这些非 $P$ 圈的读数，$\theta=(a-1)/a$，有
$$
 \begin{aligned}
      \operatorname{Cov}(f,L_b^-\mid\mathcal F_t)
         &=\theta\sum_\gamma\lambda_{a,A}(\gamma)b(k)b_*(k),\\
      \operatorname{Var}(L_b^-\mid\mathcal F_t)
         &=\theta(1-\theta)D(b)+\theta^2\operatorname{Var}_{a,A}L_b .
 \end{aligned}
$$
取 $b=b_*$，Cauchy 给 $D(b_*)\le(\chi(a,A)+1/(a-1))\operatorname{Var}(f\mid\mathcal F_t)$。积分 (3)，用[反向比较 (1)](counts.md#结论)的终端方差，得 (2)。最后由同向截断延拓。

若仅针对某个给定事件，实际只需沿 (3) 检查 $b_*$ 的方差上界，还可采用对 $A$ 的加权平均。具体说，上面 Cauchy 也能对当前 $A$ 合并使用，因而可将 $B(a)$ 换成
$$
              \frac{E[\operatorname{Var}_{a,A} L_{b_*}]}
                   {E[D(b_*)]} ,
$$
分母为零时取零。这里 $b_*$ 读 $A$，不能把只对固定测试的平均上界直接代入。

## 剩下的核

若 $\lambda(k)$ 记合并相同来访向量后的强度，取
$$
    h(k)=\frac{Z(a,A+k)}{Z(a,A)}
                            \prod_i\frac1{(A_i)_{k_i}},
$$
则 $\lambda(k)=a h(k)\sum_{\gamma:k(\gamma)=k}z_\gamma$，且
$$
       \operatorname{Var}_{a,A}L_b
         =D(b)+\sum_{k,l}\lambda(k)\lambda(l)b(k)b(l)
                         \left(\frac{h(k+l)}{h(k)h(l)}-1\right).
$$
这是指定两枚圈的结果，包含重数大于一的同一形状。若能让 (2) 中的指数积分为 $o(\log n)$ 即够所需的弱方差损失；若 $n$ 仅表示所读位置数，仍需另外避免付入原大周期的体积。这里没有得到该核的体积一致上界。

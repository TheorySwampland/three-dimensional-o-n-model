# 在原图加一张弱缝后的真实穿缝净流

**原格定理，研究推导待复核。** 沿用[整半空间](mirror.md)的半径、幂次、面窗或体窗 $f$ 和磁场单位 $a_R$。三维最近邻 $\beta_\chi$ 的全格零场自由态。可取[正下密度纪录](prefix.md)而不假设磁场全格距收敛；若有非零磁场全格距极限，则用其余同样前提可取全部充分大半径。

## 实际新增边

对每个观测点 $i$ 及其镜像 $\vartheta i$，直接加一条强度为
$$
                        \lambda_i=t f_i/a_R^2
$$
的铁磁 XY 边，$t\ge0$。在**加边以后**的零场有向整数流中，$I_i$ 表该边从 $i$ 到 $\vartheta i$ 的净流，$W=\sum_i I_i$。则
$$
 \boxed{\quad
    \log E_{\rm add}e^{sW}\le C L(t e^{|s|}),\qquad
                     L(v)=v+v^{1/\delta}\qquad (s\in\mathbb R).
      \quad}                                                       \tag{1}
$$
这里 $\delta=1-2\theta>0$，与[条件磁报告](fisher.md)或[原格的正下密度版本](prefix.md)相同。特别地，任意固定 $t>0$ 下有
$$
             \Pr_{\rm add}\{|W|\ge m\}
                      \le \exp(-\delta m\log m+C_t m)
                                                  \quad(m\ge1).
$$
这是实际有向流，不在增边后重新按未增边的磁报告边缘作归一。面窗中每点强度可取 $t/(R^2a_R^2)$，不要求原图上磁二点的平面平方和有界。

由[纯虚相位的增边单调性](../../lee/potential.md#纯虚偏移的单调性)，(1) 也适用于任意普通边减弱及任意新增边减弱。例如在 $[-R,R]\times\{0,\ldots,R-1\}^2$ 的柱上取自由侧壁，把时间边界同一位置用上述面强度相接，即得时间周期、其中一道缝减弱的真实绕数界。这里没有恢复该缝到 $\beta_\chi$，也没有增添横向周期边。

## 同一主项的上界

取 $b=t e^{|s|}$。在两侧补对称的辅助纵场
$$
          H_i=H_{\vartheta i}
                = L_0\,a_R (1+b^{\theta/\delta})e^{|s|}\lambda_i
$$
于表的支撑，其余为零。记 $\Lambda$ 为单侧 $\lambda$ 对角阵，$\widetilde\Lambda=\operatorname{diag}(\Lambda,\Lambda)$。以原系数 $t$ 加权写
$$
  C_0=\sqrt{\widetilde\Lambda}K_H\sqrt{\widetilde\Lambda}
        =\begin{pmatrix}A&Q\\ Q&A\end{pmatrix},
            \qquad d=\sqrt{\widetilde\Lambda}m(H).
$$
由[辅助纵场及初值块矩阵 (4)](mirror.md#条件抽样只加一组镜像边)在强度 $b$ 的估计，选固定 $L_0$ 足够大则
$$
   e^{|s|}\|C_0\|\le1/100,\qquad Q\succeq0,\qquad
   \operatorname{Tr}(e^{|s|}A)^4+
             e^{|s|}(\operatorname{Tr}Q+\|d\|^2)\le C L(b).         \tag{2}
$$
下文的迹幂指矩阵取幂以后作迹。证明可先在关于零面对称的有限自由盒上进行，最后取自由穷竭。各指数只读取固定的有限点表，绝对值有固定上界，极限中没有对无穷体积配分作除法。

记
$$
      Z(s)=E_0\exp\left\{\tfrac12\sum_i\lambda_i
               ( e^s z_i\bar z_{\vartheta i}
                         +e^{-s}\bar z_i z_{\vartheta i})\right\}.
$$
则 $E_{\rm add}e^{sW}=Z(s)/Z(0)$。指数展开的每个复角荷单项式系数非负，逐项先增场至 $H$，再用[正场复配偶上界 (2)](quadratic.md#正场中保留横向配偶)。令 $w=d+\xi+\mathrm i\eta$，$\xi,\eta$ 是协方差为 $C_0$ 的独立中心实高斯表，并置
$$
                 P_s=\begin{pmatrix}0&e^{-s}I\\ e^s I&0\end{pmatrix}.
$$
得到
$$
 \begin{aligned}
      Z(s)&\le E\exp\!\left(\tfrac12 w^*P_s w\right),\\
      \log Z(s)&\le -\log\det(I-C_0 P_s)
                 +\tfrac12 d^{\mathsf T}P_s(I-C_0P_s)^{-1}d .
 \end{aligned}
$$
高斯公式可先把 $P_s$ 的元素当作复变量，在小范数的 Hermite 矩阵上配方，再在该实形式的复邻域延拓。也可把复矩配对按有向圈和两端取均值的链求和。由 (2) 绝对收敛。最后一项至多 $C L(b)$。

把行列式中的 $C_0$ 换成 $D=\operatorname{diag}(A,A)$，沿两者的线段积分对数导数，代价至多 $C e^{|s|}\|C_0-D\|_1=2C e^{|s|}\operatorname{Tr}Q$，因为沿途的预解式范数至多二。每条只用 $D$ 的圈两侧相位正好抵消，故
$$
   -\log\det(I-DP_s)=-\log\det(I-A^2)
           \le\operatorname{Tr} A^2+C\operatorname{Tr} A^4 .
$$
综上
$$
                        \log Z(s)\le\operatorname{Tr} A^2+C L(b).
                                                                    \tag{3}
$$

## 同一主项的下界

保持上节所取的 $A$ 不变。以 $E_x$ 记原零场增边强度为 $x\lambda_i$ 的平均，$0\le x\le1$。记原系数 $t$ 加权的单色核为
$$
              \begin{pmatrix}B_x&F_x\\ F_x&B_x\end{pmatrix}.
$$
如[三次迹的计算](second.md#三次迹的系数)，有 $B_x\ge A$ 逐项。辅助场 $H$ 下对应的交叉块记为 $P_x'$，单侧加权均值记为 $v_x$。由撤场比较及[预解式的交叉块估计](mirror.md#一次交叉读数)，
$$
    0\le F_x(i,j)\le P_x'(i,j)+v_x(i)v_x(j)/2,\qquad
                  \|P_x'\|_{\rm HS}^2+\|v_x\|^2\le C L(b).           \tag{4}
$$
确实预解式的交叉块先按迹范数付 $C\operatorname{Tr} Q$ 的误差，余下为 $x A^2(I-x^2 A^2)^{-1}$，其 Hilbert–Schmidt 范数平方由四次迹控制。误差本身的算子范数一致有界，平方和也只付一次迹范数。

[单边导数 (1)](glue.md#单边导数)在单色单位下对每个镜像位置给
$$
              \frac{d}{dx}F_x(i,i)
                   \ge\sum_k\big(B_x(i,k)-F_x(i,k)\big)^2 .
$$
第一项先换成 $A(i,k)$ 再取正部平方。若直接减去两项乘积，会留下可能发散的三次迹。为保留二次系数，改用同一单边导数中较强的一项，
$$
        \frac{d}{dx}F_x(i,i)
           \ge\sum_k
              \frac{(B_x(i,k)^2-F_x(i,k)^2)^2}
                   {B_x(i,k)^2+F_x(i,k)^2}.
$$
分母为零的项取零。每项不小于
$A(i,k)^2-\min(A(i,k)^2,3F_x(i,k)^2)$。由 (4)，后一项至多
$$
                6P_x'(i,k)^2+C A(i,k)v_x(i)v_x(k).
$$
两下标求和合计只付 $C L(b)$。故
$$
              \operatorname{Tr} F_x
                      \ge x\operatorname{Tr} A^2-C x L(b).
$$
沿 $x$ 积分，每档加边后的对应点积是单分量核的二倍，得到
$$
             \log Z(0)=\int_0^1 2\operatorname{Tr} F_x\,dx
                     \ge\operatorname{Tr} A^2-C L(b).
$$
这与 (3) 给出 (1)。尽管 $A$ 随 $s$ 改变，上下两处始终用同一张表，不要求控制 $\operatorname{Tr}A^2$ 本身。

## 可变的穿缝测试

还可在每条缝边选定 $s_i\in[-a,a]$。将 (2) 中 $|s|$ 换成 $a$，$P_s$ 的两块分别取对角元 $e^{-s_i},e^{s_i}$。同一推导给
$$
    \log E_{\rm add}\exp\!\left(\sum_i s_i I_i\right)
       \le C L(t e^a)+C e^{2a}
                    \sum_{i,j} A(i,j)^2(s_i-s_j)^2 .                \tag{5}
$$
事实上 $\operatorname{Tr}((D P_s)^2)/2=\sum A(i,j)^2\cosh(s_i-s_j)$，更长圈按范数和四次迹支付 $C e^{4a}\operatorname{Tr}A^4$。当 $s_i$ 在放大后的距离下有一致 Lipschitz 界时，末项为 $O_a(t^2)$，常数也依赖 Lipschitz 界。对单张面或体积中的坐标矩形指示乘 $a$ 同样成立。按距离 $r$ 的二进档，两点分居矩形内外时第一点必须在宽 $O(r)$ 的边带内，只需再用 $d+1>2p$，其中 $p<3/2$ 是位置上界的幂。

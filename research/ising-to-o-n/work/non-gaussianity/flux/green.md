# 分量绝对值与隐藏符号的平方损失

**研究推导，待复核。** 取三维最近邻零场、有限 $N\ge3$、$m_*=0$ 的[整色割](../nullcone/local.md#定量的有限区域条件)，边长 $L$，$A=L^2$。给真实外界 $\sigma$，$p$ 为报告 $Y=X+\xi$ 的条件律，$X_i=a s_{0,i}+b s_{1,i}$，$a,b>0,\ ab=\beta$，参数 $-1\le t\le0$。以下的 $i,j$ 作为报告坐标下标时包括颜色。$J$ 为共同内部转动。写
$$
    s=-JY\cdot\nabla\log p,\qquad
    v=\operatorname{Proj}_{\nabla,p} JY,\qquad
    T(p)=\mathbb E_p|v|^2.
$$
投影取实光滑紧支梯度的闭包，故 $T(p)$ 是[速度平方](../nullcone/speed.md#结论)。定义
$$
    \chi_L=\frac1A\mathbb E_\pi
                  \left|\sum_i Y_i\right|^2 ,
$$
其中 $\pi$ 包括外界与报告，所有颜色和位置合起来只取一次平方。

## 结论

在给定外界的盒内再给出所有真自旋的每一实坐标的绝对值，合记为 $\mathcal R$。令
$$
    m=\mathbb E[X\mid Y,\sigma],\quad
    m_{\mathcal R}=\mathbb E[X\mid Y,\sigma,\mathcal R],
    \qquad
    V_L=\mathbb E\big|v(Y)\cdot(m_{\mathcal R}-m)\big|^2.
$$
则
$$
  \boxed{\qquad
      \frac{\mathbb E_\sigma T(p)}A
         \lesssim
            \sqrt{\chi_L\log(2L)
                  \left(\frac{\log(2L)}L+\frac{V_L}A\right)}
                        +L^{-10} .
    \qquad}                                                         \tag{1}
$$

在偶周期磁化率端点，若 $N=3,4$，则 $\chi_L\lesssim L^{1-\eta}$，某固定 $\eta>0$，由[严格磁幂](../summable/strict.md#结论)及轴向比较对横面求和。因此 $V_L\lesssim L^{1+\eta/2}$ 就能给速度的幂下降。按[速度判据](../nullcone/speed.md#结论)先可得体增压相对二次的对数改进。这里只给这个未证上界的用途。把 $v$ 直接换成 $JY$ 一般会引入每点的非零损失。

## 一个实向量场的比较

对任意光滑正的高斯混合密度 $q$，写
$$
    \delta_q b=-q^{-1}\operatorname{div}(q b),\qquad
    \mathcal E_q(b)=\mathbb E_q
       \left[(\delta_q b)^2+
                  \sum_{i<j}(\partial_i b_j-\partial_j b_i)^2\right].
$$
对光滑紧支向量场两次分部得
$$
       \mathcal E_q(b)=\mathbb E_q\left[
             \|\nabla b\|_{\rm HS}^2
                           -b^{\mathsf T}(\nabla^2\log q)b\right].
                                                                    \tag{2}
$$
若 $\nabla^2\log q$ 的非对角元皆非负，则把每个 $b_i$ 换成 $|b_i|$ 时右侧不增。绝对值可用 $\sqrt{b_i^2+\epsilon^2}-\epsilon$ 逼近。以 $\sum_i(Y_i-\mathbb E_qY_i)$ 乘这个取绝对值后的散度分部，得到
$$
       (\mathbb E_q\|b\|_1)^2
            \le\operatorname{Var}_q\left(\sum_i Y_i\right)
                                              \mathcal E_q(b).        \tag{3}
$$

在给定 $\sigma,\mathcal R$ 后报告的密度记为 $p_{\mathcal R}$。它满足 (3) 的符号条件。事实上
$$
        \nabla^2\log p_{\mathcal R}=
                  -I+\operatorname{Cov}(X\mid Y,\sigma,\mathcal R).
$$
此时每一种颜色的符号各是一个独立 Ising 模型。盒外给实场，给定报告又只添实场并撤去所观测的纵键，因为 $ab=\beta$。剩余键全非负。Ising 的正关联在任意实场下成立，$X_i$ 是符号的非负线性组合，故有结论。可见这里需要保留的是给定**全部**报告后的正关联。

按 $p_{\mathcal R}$ 对给定外界的同一向量场 $b(Y)$ 用 (3)，恢复所有平均，Cauchy 和全方差公式给
$$
   (\mathbb E\|b\|_1)^2\le
      A\chi_L\left[
           \mathbb E_\sigma\mathcal E_p(b)
                     +\mathbb E|b\cdot(m_{\mathcal R}-m)|^2
            \right].                                                \tag{4}
$$
确实 $\delta_{p_{\mathcal R}}b=\delta_p b-b\cdot(m_{\mathcal R}-m)$，交叉项给定 $Y,\sigma$ 后为零。这一步没有把实际旋转得分换成所有给定绝对值以后的旋转得分。

## 取旋转投影

投影定义给 $\delta_p v=s$，而 $\partial_i v_j-\partial_j v_i=0$，两式先按分布读取。可直接在 (4) 用 $v$，并有
$$
                \mathcal E_p(v)=\mathbb E_p s^2\le C L\log(2L).
$$
具体地先将 $v$ 乘扩张的光滑紧支截断，散度和旋度只多出截断的一阶导数乘 $v$，在 $L^2(p)$ 趋于零。固定支撑再磨光，普通散度和旋度与卷积交换，其余光滑系数的乘法项按平方收敛。固定 $L$ 时 $m_{\mathcal R},m$ 有界，足以传递 (4)。上述操作可先给定外界，最后再用 Cauchy 平均，投影由可数个测试作平方逼近即可测。角得分界由[共同旋转的延拓](ode.md#反向输运)得到。

最后
$$
       \mathbb E_\sigma T(p)=\mathbb E[JY\cdot v]
          \le M\mathbb E\|v\|_1+C A e^{-cM^2}.
$$
这里逐坐标截断 $JY$，用 $\mathbb E|v|^2\le C A$ 和每点高斯尾。取 $M=C'\sqrt{\log(2L)}$，代入 (4) 得 (1)。

## 只付未抵消的部分

还可在不引入 $\mathcal R$ 时直接用 (2)。写 $C=\operatorname{Cov}(X\mid Y,\sigma)$。令
$$
         D_L=\mathbb E\left[
                     v^{\mathsf T}Cv-|v|_{\rm c}^{\mathsf T}C|v|_{\rm c}
                          \right],
         \qquad (|v|_{\rm c})_i=|v_i| .
$$

则 $D_L\le V_L$，且 (1) 中可把 $V_L$ 换成 $(D_L)_+$。确实先对光滑紧支场施行取绝对值的步骤，只需把 (3) 的能量补入这份有号差。再按同样的截断磨光读极限，$C$ 在固定 $L$ 下有界。由全条件协方差公式，$C$ 为给出的符号 Ising 协方差的平均，加上 $m_{\mathcal R}$ 的条件协方差。前者逐元非负，差中贡献非正；后者只保留第一项即为 $V_L$。这里没有从磁二点的正性推断 $C$ 逐表非负。

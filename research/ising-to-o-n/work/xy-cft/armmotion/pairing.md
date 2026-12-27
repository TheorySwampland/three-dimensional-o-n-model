# 真实根方向上可由有限字母校准的正配对

**研究推导，待复核。** 采用[固定字母和基场](../modulus/label.md)、[维三根商](../multiplication/contact.md)及[无限外表的相对展开](posterior.md)。本页只识别**常数项和驻定一步的一阶读数**。高阶形式弧中交换两标记放大次序仍需另证。

## 向量与分母

在一份固定共形基场取固定字母律 $q_*$，固定通道从细表产生粗表，作用于粗柱测试的反向拉回记为 $K^*$。对能量三的实不变层 $\mathcal E_3$，记其真势提升为 $U_3$，根方向为 $\partial U_3 a$。由[真实根方向 (1)–(2)](../multiplication/contact.md)，有连续泛函 $D_a$ 作用于[所有多项式层权的二阶空间](../relative/reverse.md#测试空间及结论) $\mathcal S_2$，且
$$
        D_a(1)=0,\qquad D_a K^*=D_a,\qquad
        \ker D=\ker\mathcal V=\ker(\partial U_3).
$$
中式在柱函数上也可由该文 (1) 把极限指标增加一得到，再用 $K^*$ 在 $\mathcal S_2$ 的连续性。令
$$
              E=\mathcal E_3/\ker D .
$$
取 $X$ 为固定有限内盒 $F$ 的字母表，记 $p_*(x)=q_*(X=x)$，定义
$$
              s_a(x)=D_a(\mathbf1_{X=x})/p_*(x) .
$$
每格概率有共同正下界，$p_*(x)>0$，$q_*s_a=0$。可一次选定 $F$，使 $a\mapsto s_a$ 在 $E$ 上单射。事实上柱函数在 $\mathcal S_2$ 稠密，$E$ 有限维，取有限个区分全部方向的柱测试，再把它们置于同一盒内即可。不要求 $\mathcal E_3$ 本身非零。

## 单个正矩阵

在 $F$ 及完整外表上取[正则化密度](posterior.md#正则化热窗及其原格实现) $\rho_q$，$0<\lambda\le1$。用 $X$ 的边缘 $p_q$ 定义
$$
          C_q(x,x')=\frac{|\sqrt{\rho_q}(x,x')|^2}{p_q(x)},\qquad
          H_q(f,g)=\sum_x p_q(x) f(x)(C_q g)(x).
$$
对实函数，$C_q$ 为关于 $p_q$ 可逆的 Markov 核，且
$$
            \boxed{\quad
                \lambda\|f\|_{L^2(p_q)}^2\le H_q(f,f)
                                            \le\|f\|_{L^2(p_q)}^2 .
                   \quad}                                          \tag{1}
$$
逐行相加给 $\rho_q(x,x)=p_q(x)$，对称性给可逆性及上界。对下界，$\rho_q\ge\lambda\operatorname{diag}p_q$，取算子平方根再同其复共轭作张量积保留相应次序。把乘积压到 $e_x\otimes e_x$ 张成的对角子空间，得到矩阵 $[|\sqrt{\rho_q}(x,x')|^2]$ 下盖 $\lambda\operatorname{diag}p_q$。此界不含 $|F|$ 或最小字母概率。

用有限盒柱函数 $F_c=(C_{q_*}s_c)(X)$，得
$$
  \boxed{\quad
     D_a F_c= D_a K^* F_c
             =H_{q_*}(s_a,s_c)=H_{q_*}(s_c,s_a)
             =D_c K^* F_a=D_c F_a .
    \quad}                                                         \tag{2}
$$
因此同一份有限表、同一组固定试验就在根商上给出正定的实对称矩阵，允许任一标记隔一步在细表测量。矩阵的两个标量部分均来自真实报告。取 $E$ 的任意基，将这组 $F_c$ 按 (2) 的逆矩阵作线性组合，就得到 $D_a$ 的对偶柱测试。

第一处一步等式是**求整体响应以后**的驻定性。若希望在驻定截断环上推出[互易式 (6)](../relative/README.md#固定两点的比较)，仍需把各个点上分别放大的标记搬到上述配对，不能由 (2) 本身推出。

## 无限后验的一阶标记确实作用在这个商上

对[后验平均](posterior.md#可在两份实际律间直接使用的导数) $\mathcal H$，在基态 $q_*$ 取标记 $\psi_\infty$。它按 (1)、(6) 的指数尾属于 $\mathcal S_2$，并且第一节的 $D_a$ 可作用于它。这里 $Y_n$ 用 $B_{r+n}\setminus F$ 的全部字母。设 $z_{*,n}=\sqrt{q_{*,B_{r+n}}}$，定义
$$
    w_n(a)(z)=\frac{D_a(\mathbf1_{B_{r+n}=z})}{2 z_{*,n}(z)} ,
$$
分子表示整份盒记录取值 $z$ 的指标。虽然分母未必有共同正下界，仍有
$$
      2\|w_n(a)\|_2
           =\sup_{\|g\|_{L^2(q_*)}\le1,\ g\text{ 只读 }B_{r+n}}
                     |D_a(g)|\le C(1+n)^m\|a\| .
$$
最后用 $D_a$ 在 $\mathcal S_2$ 上连续及 $E$ 有限维。因此 $w(a)\in\mathcal Z_\tau$ 对所有 $\tau>0$ 均成立。代入后验平均的导数，逐层相消即得
$$
                 \boxed{\qquad L_{q_*}\big(w(a)\big)
                                    =D_a(\psi_\infty).\qquad}        \tag{3}
$$
对矩阵值 $\rho_q$ 的光滑函数同样成立，按基点微分对 $\psi_\infty$ 取固定线性组合即可。其一步拉回 $K^*\psi_\infty$ 属于 $\mathcal S_2$，并有相同的 $D_a$ 读数。因而无限外表不会在常数项的根商上引入额外方向。

具体地，若两份实际表 $q_i,q_i'$ 同趋于此基场的字母律，归一割线
$$
            \frac{z(q_i')-z(q_i)}{\|z(q_i')-z(q_i)\|_\tau}
                     \rightharpoonup w(a)\quad\text{于 }\mathcal Z_\tau ,
$$
则所有上述标记的相对差都有 (3) 的极限。仅需每只固定盒上的收敛，因为归一割线有界。特别用 (2) 的有限表可恢复此 $a$。没有证明任一峰的割线一定落在 $w(E)$。

还可把 (2) 中的系数换成实际输入的一份近似。对共同的 $q$ 和 $q'$，只对**测量对象**作差，保留同一个 $F_c(q)=C_qs_c$。则
$$
 \left|(q'-q)\big(F_c(q')-F_c(q)\big)\right|
                          \le C_{F,\lambda}\|c\|\,d^2,\qquad
              d=\|z(q')-z(q)\|_\tau .
$$
因后验相对展开给 $\|C_{q'}-C_q\|\le C_{F,\lambda}d$，固定盒的边缘差也至多 $C_F d$。把 $F_c$ 同时换成 $K^*F_c$，只多用一只固定扩大盒。因此在同一处比较一步时，冻结近表系数可按真实步长平方计费。

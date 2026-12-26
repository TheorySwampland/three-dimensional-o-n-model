# 投影余场的双线性界与自适应分组

**研究推导，待复核。** 在[整色有限割](../nullcone/local.md#定量的有限区域条件)中令 $L$ 为边长，$A=L^2$。固定外界 $\sigma$ 和参数后的报告律 $p$ 是独立标准正态加长度至多 $CL$ 的位移。以下分解对给定外界作。写 $V=JY$，对任意有限二次矩概率 $q$ 记
$$
      v_q=\operatorname{Proj}_{\nabla,q} V,\qquad
      w_q=V-v_q,\qquad T(q)=\int |v_q|^2dq .
$$
投影取光滑紧支实函数的梯度在 $L^2(q)$ 中的闭包。$\int w_q\cdot\nabla f\,dq=0$。不需要 $v_q$ 有全局平方可积原函数。

## 结论

任给 $K\ge1$，可测地分解 $p=\int q_z\,d\lambda(z)$，使
$$
 \boxed{\begin{aligned}
    &\left|\int f w_{q_z}\cdot\nabla g\,dq_z\right|^2
          \le K \int|\nabla f|^2dq_z \int|\nabla g|^2dq_z,\\
    &\int I(q_z\mid p)\,d\lambda(z)
       \le \frac{C}{K}
                \left(\int T(q_z)\,d\lambda(z)-T(p)\right)
       \le C A/K .
 \end{aligned}}                                                    \tag{1}
$$
第一式对几乎每组和全部光滑紧支实 $f,g$ 成立，左边开方内的双线性型对 $f,g$ 反对称。第二式用[低 Fisher 分解](../nullcone/refine.md#有限维引理)的 Fisher 信息。区别是此处直接用投影能量的增加付费，因而不要求另有组内 Poincaré 界。[转回压强](phase.md)也只须 (1) 的第一行。

## 一次分裂

给定当前组 $q$，若第一式有严格违反，取这样的一对测试 $f,g$，令 $f_0=f-\int f\,dq$。选 $\epsilon>0$ 只依赖 $\|f\|_\infty$，使 $\epsilon\|f_0\|_\infty\le1/2$。按同一权重分成
$$
       dq_\pm=(1\pm\epsilon f_0)dq .
$$
取随机公平符号 $\eta$，先取 $\eta$ 再取 $q_\eta$。在新的联合空间，允许按符号分别取梯度，旧梯度空间是其中的闭子空间。新投影平方范数的增量为
$$
         \Delta T=\frac{T(q_+)+T(q_-)}2-T(q)
             =\mathbb E\|v_{q_\eta}-v_q\|^2 .
$$
新空间允许测试 $\eta\nabla g$，它和旧余场的配对为 $\epsilon\int f w_q\cdot\nabla g\,dq$。该测试的总平方范数等于 $\int|\nabla g|^2dq$，故
$$
          \Delta T
            \ge\epsilon^2
                 \frac{|\int f w_q\cdot\nabla g\,dq|^2}
                                {\int|\nabla g|^2dq}
            >K\epsilon^2\int|\nabla f|^2dq .
$$
严格违反时分母必为正。另一方面两组相对 $p$ 的平均 Fisher 信息增量为
$$
       \Delta I=\int
                  \frac{\epsilon^2|\nabla f|^2}
                                {1-\epsilon^2 f_0^2}\,dq
             \le\frac43\epsilon^2\int|\nabla f|^2dq .
$$
这正是第二行不计常数的逐步比较。

## 传到无限历史

从 $p$ 开始依次分裂。为明确选取规则，列举一张可数稠密光滑紧支测试表，稠密按共同紧支撑上的 $C^1$ 范数读取。将测试对与正有理数 $b$ 一起列举。每步选第一个违反第一式且
$$
      \epsilon^2|\textstyle\int f w_q\cdot\nabla g\,dq|^2
                     > b \int|\nabla g|^2dq
$$
的编号。若不存在，就维持当前组且给一枚无效的公平符号。投影可由测试表的梯度逐步正交化取得，因而选择可测。

记 $q_m$ 为沿公平历史 $z$ 前 $m$ 步所得。总平均 $\Delta T$ 之和不超过 $\int |V|^2dp$，所以总平均 Fisher 信息不超过 $C A/K$。按[熵与 Fisher 信息](../nullcone/refine.md#熵预算)，总平均相对熵也有界，允许常数依赖该盒。因此相对 $p$ 的密度鞅在历史与 $p$ 的乘积空间一致可积，收敛到密度，几乎处处历史的终端律 $q_z$ 有总质量一，所有有限步都是终端的条件平均。Fisher 信息按平方根密度的弱梯度下半连续。也有
$$
   \frac1{2^m}\sum_{\text{前缀}}T(q_m)
                 \ \uparrow\ \int T(q_z)\,d\lambda(z).
$$
事实上在终端联合概率上，第 $m$ 层的梯度空间只读前 $m$ 个符号。这些空间递增，其并的闭包恰是允许任意历史的逐组梯度空间，由可数测试表和柱函数逼近。投影 $v_{q_m}$ 因而在联合二次均值收敛至 $v_{q_z}$。这也证明第二式中的准确增量界。

取子列使投影在几乎每个历史下以 $L^2(q_z)$ 收敛。为避免换动各层积分的参考，注意
$$
     \int f v_{q_m}\cdot\nabla g\,dq_m
        =\mathbb E[f v_{q_m}\cdot\nabla g\mid z_1,\ldots,z_m] .
$$
右侧将 $v_{q_m}$ 改为 $v_{q_z}$ 的误差在平均绝对值中趋零，其余按条件期望鞅收敛。故可再取共同子列使所有测试对的配对以及梯度二次矩逐历史收敛。若终端组有严格违反，就有某个固定编号在这条子列上最终一直符合分裂要求。每个这样时刻选择的编号不会更大，其 $\Delta T$ 至少为前面有限张表上的正门槛最小值。但几乎处处沿历史 $\sum_m\Delta T$ 有限，由总平均界及非负性即得。这证明第一式。

## 带权的投影平方

在满足第一式的任一组上，简写 $q,v,w$。对有界光滑实函数 $h$，有界一阶导数即够，
$$
       \boxed{\qquad
           \left|\int h^2 w\cdot v\,dq\right|
              \le 2\sqrt K
                       \sqrt{\int|\nabla h|^2dq}
                       \sqrt{\int h^2 |v|^2dq} .
               \qquad}                                             \tag{2}
$$
取 $f=h\cos(\tau F)$ 和 $g=h\sin(\tau F)$，$F$ 光滑紧支，$\tau>0$。反对称性和 (1) 给
$$
      \tau\left|\int h^2 w\cdot\nabla F\,dq\right|
          \le\sqrt K\int(|\nabla h|^2+\tau^2 h^2|\nabla F|^2)\,dq.
$$
可先在大球截断 $h$ 并送半径趋于无穷。取 $\nabla F$ 在二次均值中逼近 $v$，优化 $\tau$ 得 (2)。

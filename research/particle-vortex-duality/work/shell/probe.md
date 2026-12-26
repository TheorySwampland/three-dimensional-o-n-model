# 任意强度的软探针与真实贯穿簇

**有限图推导，待复核。** 对[整簇触及](reach.md)加入一张软探针 $g\ge0$，可一直取到硬极限。起图、横向簇及 $T>0$ 采用[无加项第一矩](palm.md)的规范。定义
$$
       G_C=\sum_{i\in C}g_i r_i,\qquad
       \tau(h,g)=K_{h+g}(h,g),\qquad
       b(T)=\sqrt{1+2T}\left(1+\frac{1}{2T}\right)^T .
$$
左边读原场下按 $U_A V_A/T$ 抽取的横向 FK 簇，右边的曲率把原有场端并为同一组并额外接入 $g$。两组支撑允许重叠。则
$$
          \boxed{\quad
           T\,\mathbb E_{uv}\tanh G_A\le 2b(T)\,\tau(h,g).
             \quad}                                                 \tag{1}
$$
当 $g=t\mathbf1_S$ 且 $t\to\infty$ 时，$\tau(h,g)\to\tau_S$，见[有限探针与硬集合](../../../ising-to-o-n/work/xy-cft/arm/hit.md#有限探针与硬集合)。取导数用作小探针时，[单臂磁化估计](palm.md#不带加项的比较)还可去掉系数二。

## 一枚额外的横向符号

按[共同换色](colour.md#一张表上的连续换色)把每条场路以概率 $p$ 换成 $Y$ 色。令 $D$ 表当前内部开边及振幅。对应于一枚簇的两个数写成
$$
        a_C=\sqrt p\,H_C,\qquad b_C=G_C .
$$
条件于 $D$，各簇是否含 $Y$ 场腿相互独立，概率为 $1-\operatorname{sech}a_C$。含此腿的簇称为有标。令 $Z_g=\sum_{C\ {\rm 有标}} b_C$，则
$$
 \mathbb E[\tanh Z_g\mid D]\le
       L(D):=\tanh\left(\sum_C
          \operatorname{arctanh}(\tanh a_C\,\tanh b_C)\right).       \tag{2}
$$
事实上 $(x+y)/(1+xy)$ 在 $0\le x,y\le1$ 上递增且分别凹。把每项 $\tanh b_C$ 先乘有标指示，再逐项用独立性和 Jensen，最后用 $1-\operatorname{sech} a_C\le\tanh a_C$ 即得。

原图上引入一枚独立公平符号 $\epsilon$，乘 $\exp(\epsilon\sum_i g_iY_i)$ 后归一。当前场为 $(\sqrt{1-p},\sqrt p)h$。给定 $D$ 时，$\epsilon$ 的新条件均值恰是 $L(D)$，原 $D$ 的改权因子为
$$
       W(D)=\tfrac12\sum_{\epsilon=\pm1}
                  \prod_C\frac{\cosh(a_C+\epsilon b_C)}{\cosh a_C}.
$$
这是对原有独立簇号按 $\cosh(\sum_C b_C \sigma_C)$ 改权的平均。

## 两个递增量

$L(D)$ 随横向振幅及开边递增。对两簇合并，只须
$$
 \frac{\cosh(a+a'+b+b')}{\cosh(a+a'-b-b')}
     \ge\frac{\cosh(a+b)}{\cosh(a-b)}
         \frac{\cosh(a'+b')}{\cosh(a'-b')}.
$$
按和角展开即来自
$\tanh(a+b)\tanh(a'+b')\ge\tanh(a-b)\tanh(a'-b')$。
$W(D)$ 也递增。确实，现有簇号是独立的带非负场 Ising 符号，合并相当于在两簇号之间加强铁磁边到无穷。把 $\cosh(\sum_C b_C \sigma_C)$ 展开为符号单项式的非负和，用 Griffiths 即知随边强及非负场上升。它也随各 $b_C$ 不减。

按[横向振幅与开边的正关联](reach.md#有标簇的触及)，$\mathbb E_p L\le\mathbb E_p[LW]/\mathbb E_p W$。令 $F_{h,g}(c)$ 为 $h,g$ 相对角余弦 $c$ 的两场配分，得到
$$
    \mathbb E\tanh Z_g\le
       \frac{F_{h,g}(\sqrt p)-F_{h,g}(-\sqrt p)}
            {F_{h,g}(\sqrt p)+F_{h,g}(-\sqrt p)}
                    \le 2\sqrt p\,\tau(h,g).                        \tag{3}
$$
首步取新的 $\epsilon$ 均值，末步按[端角乘积的双向比较](reach.md#统一到初始图)。给定任意削弱振幅时同样成立，右侧曲率可由相位单调性放大到原图。

## 回到单条换色

在[吸收引理](palm.md#删除另一条不换色的贯穿)中，用单条换色所处簇的 $\tanh G_A$ 代替原有的 $F_A$。当这条路被换色而其它贯穿未换色时，仍可有同端路径被换色，$\tanh Z_g$ 至少为目标量。先选另一条保持第一色的贯穿，不影响读数。因此按该文 (3)、(4) 同一证明，有
$$
     T\,\mathbb E_{uv}\tanh G_A
                    \le 2 p^{-1/2}(1-p)^{-T}\tau(h,g).
$$
优化得到 (1)。特别地，对任意非负测试 $g$，$T\ge1$，
$$
       \Pr_{uv}\{G_A\ge1\}
                   \le C\,\tau(h,g)/\sqrt T .
$$
若探针自相关很大，右侧使用的是加入整个探针以后的混合角响应。

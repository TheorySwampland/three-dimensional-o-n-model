# 一次删支的二阶矩与两个开分支

研究推导，待复核。沿用[共同分支](component.md)，允许任意有限零场铁磁 XY 图、半径平方 $0\le P\le1$。负四阶累积量只控制两层开迹配对不同的质量。下列恒等式将**配对相同而又连在一起**的部分也保留，并给出它在删图过程中的方向。

## 一支和两支

简写 $G_{ab}=G_P(a,b)$，以 $\mu_{ab}$ 表示[开端测度](component.md#开端的损失)中两外标签所在共同分支的边缘，保留该支全部时间。它有质量 $G_{ab}$。给定此支 $\Gamma$，把该支的两套时间从各点分别扣除，剩余比例相乘后乘 $P$，记为 $P^\Gamma$。置
$$
 \begin{aligned}
   \Delta^\Gamma_{cd}&=G_{cd}-G_{P^\Gamma}(c,d),\\
   M_{ab;cd}&=\int\Delta^\Gamma_{cd}\,d\mu_{ab}(\Gamma),\\
   d_{abcd}&=-\kappa(X_a,X_b,X_c,X_d).
 \end{aligned}                                                     \tag{1}
$$
则 $M$ 非负，交换 $ab$ 与 $cd$ 不变，且
$$
      \boxed{\qquad
           M_{ab;cd}=2d_{abcd}+C_{ab;cd}.
              \qquad}                                              \tag{2}
$$
其中 $C$ 为一个非负的连通质量。具体地，在双份作用下以
$$
         (X_a+X'_a)(X_b+X'_b)(X_c-X'_c)(X_d-X'_d)                  \tag{3}
$$
作为外标签，$C$ 是四枚外标签同处一个共同分支的质量。所有重合点仍按不同外标签处理。

确实，(3) 在实色表示中前两腿同为余弦、余弦，后两腿同为正弦、正弦，后两项的负号相抵。故两层开迹都按 $ab;cd$ 配对。积分后由原副本独立性，(3) 的总质量为
$$
    2\big(E X_aX_bX_cX_d + E X_aX_b E X_cX_d
                 - E X_aX_c E X_bX_d - E X_aX_d E X_bX_c\big)
       =G_{ab}G_{cd}-2d_{abcd}.
$$
分处两支时，先保留 $\Gamma_{ab}$，给余表插入另两枚外标签。按[分支换元](component.md#删根)，所得质量为 $\int G_{P^\Gamma}(c,d)\,d\mu_{ab}=G_{ab}G_{cd}-M_{ab;cd}$。这一步只要求两支不共享副本和配对，不要求顶点不重合。交换两支顺序证明对称性，扣除这部分得 (2)。又 $d_{abcd}$ 为三项正交亏损之和，由全局转角下四指标张量的恒等式
$$
        E X_aX_bX_cX_d
           = E X_aX_bY_cY_d + E X_aX_cY_bY_d + E X_aX_dY_bY_c
$$
即得。每项正交亏损的两倍是[四色插入](component.md#传递四阶亏损)的质量，那里两层开迹的配对不同，四腿必在同一共同分支中。

综上，$M$ 有一份全由连通四腿组成的正测度 $\nu_{ab;cd}$，即 (3) 的连通部分与上述三份四色插入之和。对于[按根时间删一支](component.md#删根)和[任意逐边抽稀](thinning.md)，都有
$$
    \mathbb E M'_{ab;cd}\le M_{ab;cd}.
$$
事实上分别有精确的积分公式
$$
    M_{ab;cd}-\mathbb E M'_{ab;cd}
        =\int T_i(\Gamma)\,d\nu_{ab;cd}(\Gamma)
 \quad\text{或}\quad
        \int(1-r(\Gamma))\,d\nu_{ab;cd}(\Gamma),                   \tag{4}
$$
$T_i$ 为外标签所在共同分支在 $i$ 的 $\alpha$ 时间之和。因为未命中这一支时，余表仍须四腿连通，分解因子与真空相同。这也分别适用于 $C$ 与 $d$。

## 真空删根的跳变

在 $i$ 按 $\alpha$ 时间删一支，写 $G'=G_{P'}$，$\Delta_{ab}=G_{ab}-G'_{ab}$。有
$$
 \boxed{\begin{aligned}
  &\mathbb E_i[\Delta_{ab}\Delta_{cd}]
                        +M_{ab;cd}-\mathbb E_i M'_{ab;cd}\\
  &\quad=
      \int T_i(\Gamma)\Delta^\Gamma_{cd}\,d\mu_{ab}(\Gamma)
       +\int T_i(\Gamma)\Delta^\Gamma_{ab}\,d\mu_{cd}(\Gamma).
 \end{aligned}}                                                   \tag{5}
$$
特别
$$
       \mathbb E_i[\Delta_{ab}\Delta_{cd}]\le 2M_{ab;cd}.            \tag{6}
$$

为证 (5)，记两支分开的质量为 $U=G_{ab}G_{cd}-M_{ab;cd}$。根命中外腿所在两支任意一支的权恰为两支的 $T_i$ 之和。先后各保留一支，得到
$$
 U-\mathbb E_i U'
   =\int T_i(\Gamma)G_{P^\Gamma}(c,d)\,d\mu_{ab}
          +\int T_i(\Gamma)G_{P^\Gamma}(a,b)\,d\mu_{cd}.
$$
由[二点的一次损失](component.md#开端的损失)，$\mathbb E_i\Delta_{ab}=\int T_i\,d\mu_{ab}$。代回展开 $G'_{ab}G'_{cd}$ 即得 (5)。两项各由 $M_{ab;cd}$ 上界，再用 (4) 得 (6)。

## 整窗与根的平均

令 $f\ge0$，用下标 $f$ 表示各外腿都按 $f$ 求和，记 $g=G(f,f)$、$M=M_{ff;ff}$。若 $g>0$，令 $\mathbf E_f$ 为 $\mu_{ff}/g$ 下均值，$h(\Gamma)=\Delta^\Gamma_{ff}/g\in[0,1]$。则
$$
        \mathbf E_f h=M/g^2,\qquad
        \sum_i w_i\,\mathbb E_i(\Delta_{ff}/g)^2
                \le 2\mathbf E_f\left[h\sum_i w_i T_i\right]       \tag{7}
$$
对任意非负根权 $w_i$ 成立。尤其对 $N$ 个点取均匀平均，不要求单点估计，
$$
   \frac1N\sum_i\mathbb E_i(\Delta_{ff}/g)^2
       \le \frac2N \sqrt{M/g^2}\,
                        \left(\mathbf E_f(\textstyle\sum_i T_i)^2\right)^{1/2}.
$$
原图 $M/g^2$ 小和共同开支总时间的二阶矩界可分开检验。对 $\alpha$ 开迹本身的时间 $T_i^o$，有更直接的逐点结果
$$
  \mathbf E_f T_i^o=\frac{G(f,i)^2}{2P_i g}
$$
只在 $P_i>0$ 时使用。这里没有把共同分支时间替换为开迹时间，也没有把 $M$ 换成单独的 $d$。[长路](chain.md)说明逐图只用通常的二点和四点可能丢掉指数因子。

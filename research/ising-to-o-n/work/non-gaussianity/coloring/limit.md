# 在连续极限中保留整份无色真空圈的占用

**研究推导，待复核。** 取三维最近邻球面图，零场、$N\ge3$、W 和[可积二荷纪录](../polar/moment.md)，使用共同的磁链子列。本页不要求二荷余核为零。以下只保存每枚圈的空间占用测度，允许不同编号有相同的测度，不假定已知其先后次序。格点时在足够大的有限偶周期图操作。

## 无色表与独立染色

按[指定真空圈](../insert/sample.md#真空圈的大小)取强度 $N/2$ 的裸圈，给定每个格点的共同总时间恰为一。包括全部零步圈。写
$$
       L_{\gamma,R}=\frac1{m_R}\sum_i T_i^\gamma\delta_{i/R}
$$
为各圈的定标占用。可以再取子列，得到可数份非零的局部有限正测度 $(L_\gamma)$，满足
$$
         S_2(v)=\sum_\gamma L_\gamma(v)^2<\infty
                              \quad\text{几乎处处}                   \tag{1}
$$
对每个光滑紧支实窗 $v$ 成立，并有所有固定高矩。对任意有限组这样的窗，保留各圈读数组成的平方可和表，可使格点表按同一编号共同依分布收敛。允许补零。

在该表上取条件独立的均匀颜色 $\xi_\gamma\in\{1,\ldots,N\}$。对实列 $b$ 记
$$
      \bar b=\frac1N\sum_i b_i,\qquad
      D_b(v)=\sum_\gamma (b_{\xi_\gamma}-\bar b)L_\gamma(v).
$$
则整份 $D_b$ 的联合律就是[连续张量](../frequency/residual.md#等式)在所有对角无迹方向 $\operatorname{diag}(b-\bar b)$ 的联合律。特别地
$$
          \boxed{\quad
              \mathbb E\sum_\gamma L_\gamma(dx)L_\gamma(dy)
                              =\tfrac N4 K(x-y)\,dx\,dy .
                  \quad}                                            \tag{2}
$$
这里 $K$ 为原二荷核；在 $K=2\alpha^2G^2$ 时正好是 $N\alpha^2G^2/2$。

## 同一份编号

取非负光滑窗 $v_j$，在第 $j$ 座整数盒上至少为一，支撑在稍大的盒内。固定 $j$，令 $l_\gamma=L_{\gamma,R}(v_j)$。由[小圈的二次尾](../insert/sample.md#真空圈的大小)，有
$$
     \sup_R\mathbb E\Big(\sum_\gamma l_\gamma^2\Big)^p<\infty,\qquad
     \lim_{a\downarrow0}\limsup_R
           \mathbb E\sum_{l_\gamma<a} l_\gamma^2=0                  \tag{3}
$$
对任意固定整数 $p\ge1$。沿实现极限的有限图序列使用，可用可数多窗和有理截断值对角选取体积。初始有限项各自也有有限矩。

选充分小的正数 $c_j$，使 $u_\gamma=\sum_j c_j L_{\gamma,R}(v_j)$ 满足 $\sum_\gamma u_\gamma^2$ 的期望一致有界。例如使
$\sum_j c_j \sup_R(\mathbb E\sum_\gamma L_{\gamma,R}(v_j)^2)^{1/2}$
有限。按 $u_\gamma$ 降序排列，并列时在读颜色前打破。给定 $a>0$，第 $M$ 项以后若仍有 $l_\gamma\ge a$，则 $\sum u_\gamma^2\ge M c_j^2 a^2$。用 Markov 和 (3) 的高矩先取 $M\to\infty$，再送 $a\downarrow0$，得到
$$
        \lim_{M\to\infty}\limsup_R
             \mathbb E\sum_{\gamma>M} L_{\gamma,R}(v_j)^2=0 .
$$
逐个编号的局部测度紧性来自每座盒的质量界；取联合子列后由此尾估计升到平方可和表。对有号窗用 $v_j$ 的倍数覆盖绝对值。各固定高矩仍由 (3) 传递。

## 给定颜色

有限图上独立均匀染色，给定每点每色总量后，所有分色的平方半径边缘正是物理图的逐轴平方振幅。由 Poisson 分割，每色未给定总量时的径向 Laplace 变换含一份行列式负二分之一次幂，给定各点的全色总量后得到条件角图的卷积。也可按[独立实色](../amplitude/sparse.md#给定无色圈的独立染色)计算，那里保留成单个余量的零步部分在染色后正是参数全为 $1/2$ 的 Dirichlet 分配。因此无迹格点量就是上式用 $L_{\gamma,R}$ 的独立中心和。截在前 $M$ 项的二阶误差由刚才的尾估计控制，这就识别了连续极限中的整份联合律。取 $\bar b=0,\ \overline{b^2}=1$，先按颜色算协方差，再用张量协方差即得 (2)。允许先在可数稠密测试上用条件均方收敛；由 (2) 与局部平方可积性，在每座紧盒上取局部 Fourier 系数能给随机分布版本。

另有固定高次的正测度也随之收敛。取有限个互异圈编号求和，在每圈上放至少两枚位置标记、对每个标记积分相应占用。在任意固定紧区，这些求和乘积都由 $S_2(v_j)$ 的固定幂控制，任一编号大于 $M$ 时先提出一份二次尾，再用高矩消去。所以其期望也取到极限。这些测度可直接用[有限图的指定圈公式 (2)](../insert/sample.md#真空圈的大小)计算，尤其不另添趋小圈形成的对角质量。

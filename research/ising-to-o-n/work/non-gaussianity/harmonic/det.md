# 扣去两圈主项后的三阶正则行列式

**研究推导，待复核。** 用[后验重叠](white.md)的全部设置。这里取 W 及宽二荷纪录上的一条分离磁核共同子列，不要求 $v_R\to\infty$。在固定小耦合下，将唯一可能发散的量写成局部平方积分，其余有精确极限。即使先给真面再自适应报告，也只需在极限中保留精度的弱算子极限。

## 记号

按 $R^{-3}$ 的格胞体积将计数测度中的向量等距放进 $L^2$。算子在其余方向补零，固定长方体 $D$ 的边缘格胞放到稍大的盒中。取共同子列使
$$
     G(0,z_R)/g_R\longrightarrow g(z)
          \qquad(z_R/R\to z\ne0)
$$
在所有需要的分离紧集局部一致，见[分离极限](../fock/cumulant.md#分离极限与匹配高斯)。记 $A_\infty$ 为 $D$ 上核 $g(x-y)I_N$ 的算子。真面位置若有移动，要求定标后收敛且保留正空带。$B_\infty$ 为 $g(x-\theta y)I_N$，其中 $\theta$ 是极限镜像，未预给面时取零。令 $C_\infty=A_\infty-B_\infty$。

设记录给出的实际精度矩阵 $\Theta_R$ 满足 $0\preceq\Theta_R\preceq T I$，假设在格胞嵌入下按弱算子拓扑依概率收敛至 $\Theta$。取
$$
  H_\infty=C_\infty^{1/2}
        (I+C_\infty^{1/2}\Theta C_\infty^{1/2})^{-1} C_\infty^{1/2},
  \qquad \Sigma=H_\infty^{\oplus h},\qquad
             \Sigma_0=A_\infty^{\oplus h}.
$$
如真、参考没有预给资料和报告，$\Sigma=\Sigma_0$。若精度只按分布收敛，以下极限相应按分布读取。

给定 $h$ 份后验和固定 Lipschitz 矩阵窗 $F_{ij}$，$i<j$。记 $\mathcal P$ 为上三角块是乘法 $F_{ij}$、其余按转置补成的对称阵，对角块零。$\mathcal P_R$ 为格点版本。允许复数，迹和张量积均取双线性。置
$$
 \begin{aligned}
     c_F(x,y)&=\operatorname{tr}\!\big(F(x)F(y)^{\mathsf T}\big),\\
     D(F)&=\int_D dx\int_{\mathbb R^3}dy\,g(x-y)^2
      \left[\mathbf1_D(y)c_F(x,y)
                 -\mathbf1_{\{|x-y|_\infty\le1\}}c_F(x,x)\right].
 \end{aligned}
$$
第一项在 $y\notin D$ 取零。两项在同一括号内积分。

## 结论

取 $X$ 为减去高斯后验均值后的 $h$ 份真实样本拼接。则 $t$ 在充分小的固定复圆盘内，
$$
 \boxed{\begin{aligned}
    &e^{-\frac12 t^2 v_R\sum_{i<j}\int_D c_{F_{ij}}(x,x)\,dx}
       \ \mathbb E_P[e^{t X^{\mathsf T}\mathcal P_R X/2}\mid\mathcal F]\\
    &\quad\longrightarrow
         \det{}_3(I-t\Sigma\mathcal P)^{-1/2}\,
       \exp\!\left\{
          \frac{t^2}{2}\sum_{i<j}D(F_{ij})
         +\frac{t^2}{4}
              \operatorname{tr}\big[(\Sigma\mathcal P)^2
                                   -(\Sigma_0\mathcal P)^2\big]\right\}.
 \end{aligned}}                                                     \tag{1}
$$
采用 $\log\det{}_3(I-T)=-\sum_{k\ge3}\operatorname{tr}(T^k)/k$ 在零附近的支。最后的迹取在**两个平方的差**上。收敛局部一致。若精度依概率收敛，则可取任意固定 $L^p$ 收敛，圆盘依赖 $p$。对固定阶导数也成立。若只用一份独立双层的常数同色耦合，奇数步的层圈全部消失。

## 有限部分

先在格点按[两步圈 (3)](white.md#只有两步的圈)的方式扣除同点读数。对每个矩阵窗 $F$，
$$
 \operatorname{tr}(A P_F A P_F^{\mathsf T})
                 -v_R\int_D c_F(x,x)\,dx \longrightarrow D(F).
$$
确实在距离小于 $\delta$ 的部分，用 Lipschitz 差和盒边界带，两项合计绝对积分至多 $C\delta^{4-2\rho}$。格点同点项在相减后消失。余项用分离核的收敛和 Riemann 和，盒指示的块边界为零测集。将 $v_R$ 乘的格点和换成积分，费用 $O(v_R/R)=o(1)$。同一估计证明 $D(F)$ 的绝对收敛。

## 算子理想

[平移小盒的短距切分 (3)](weighted.md#初图磁核的短距部分)给 $A\to A_\infty$ 于 Schatten 三范数。具体地，对固定切分宽 $\delta$，远距部分按支配收敛在 Hilbert–Schmidt 范数收敛，包括靠近零距离处的一阶截断因子。余下近距项的三范数至多 $C\delta^\eta$。真面预测协方差 $B_0$ 在二范数下收敛至 $B_\infty$，由跨面连续性即可，且迹范数一致有界。故 $B_0\to B_\infty$ 于 Schatten $3/2$ 范数。

有界弱算子收敛的 $\Theta_R$ 夹在两份三范数收敛的因子间，给出 $3/2$ 范数收敛。先将两侧截成固定有限秩，再用 Schatten Hölder 即可。故写 $C=A-B_0$，有 $C\Theta_R C\to C_\infty\Theta C_\infty$ 于此范数。又
$$
     C-H=C\Theta_R C-C\Theta_R H\Theta_R C .
$$
对第二项，可先用
$H=C^{1/2}(I+C^{1/2}\Theta_R C^{1/2})^{-1}C^{1/2}$ 及同一有限秩逼近给出 $H\to H_\infty$ 于算子范数，再将中间的 $\Theta_R H\Theta_R$ 当作有界弱收敛因子。由此 $A-H\to A_\infty-H_\infty$ 于 $3/2$ 范数。所有这些逼近在精度的固定有界球上一致，因而也适用于随机精度。

格点乘法 $\mathcal P_R$ 与转置均强收敛，故 $H^{\oplus h}\mathcal P_R\to\Sigma\mathcal P$ 于三范数。利用 $3/2$ 范数的差和三范数的因子得到平方差的迹收敛。三步以上的迹级数则在小圆盘一致可和。于是高斯行列式有 (1) 右边的极限。用[多份真实后验的配分比 (1)](matrix.md#结论)即可换回真实配分。

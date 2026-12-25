# 共形之前的带迹应力与平移 Ward 恒等式

**条件定理，研究推导待复核。** 在三维最近邻零场自由 XY 的 $\beta_\chi$，取一个有伸缩律、实分量二点为 $\delta_{ij}|x-y|^{-2\Delta}$ 的磁场子列极限，$1/2<\Delta<1$。假设[标准柱曲率的固定比例删边比较](spectrum.md)及[齐次 Poisson 真报告的单环匹配检验](palm.md#从单环取得此版本)。两项都仍须在 XY 证明。这里不预设共形，也不使用谱中的标量缺口。

从[局部速度响应 (9)](response.md#剩下的系数)的两类三阶读数定义
$$
      A_{ijab}=C^0_{ijab}-\tfrac12(D^0_{ijab}+D^0_{ijba}),\qquad
      \boxed{\quad
      T_{ib}=-\tfrac13\left(2 A_{ikkb}-A_{kkib}\right).
      \quad}                                                        \tag{1}
$$
重复指标求和。这是原格磁测试可实现的局部插入，先取固定窗口的磁极限，再用该文 (1)–(2) 的有限移位取常数项。对 $F=\prod_k\Phi^{a_k}(f_k)$ 为任意光滑紧支磁窗乘积，在与 $K=\bigcup_k\operatorname{supp} f_k$ 分离处，有
$$
 T_{ib}=T_{bi},\qquad
 \partial_b T_{ib}=0,\qquad
                 \operatorname{tr} T=-\tfrac12\mathcal U,             \tag{2}
$$
其中 $\mathcal U$ 是[三阶纯迹标量](../stress/scalar.md#全部互离的混合核)。等式先按与 $F$ 的分离配对理解。对任一紧支光滑 $v$，若 $v$ 在各磁窗的邻域等于各自常向量 $v_k$，则
$$
  \boxed{\quad
   \int \partial_a v_j(x)\,\langle T_{ja}(x)F\rangle\,dx
       =\sum_k E\!\left[\Phi^{a_k}(-v_k\cdot\nabla f_k)
                             \prod_{m\ne k}\Phi^{a_m}(f_m)\right] .
  \quad}                                                            \tag{3}
$$
故 $T$ 非零。可取同分量两个支撑互离的小非负磁窗，只平移其中一个，使两窗的中心距离单调改变。二点幂律给出非零右侧。

这里的 $T$ 是由离散伸缩展开取常数项得到的带迹应力。没有在本页断言此选择在所有连续伸缩下无对数混合，也没有把 (3) 延拓到一般速度穿越磁窗的接触分布。迹的识别不受这一选择影响。

## 局部微分算子

以下固定 $F$，在 $\mathbb R^3\setminus K$ 计算，将与 $F$ 的配对略去。设
$$
        B_{ija}=B^0_{ija}-\partial_b D^0_{ijab}.
$$
对在 $K$ 附近为零的 $v$，或更一般地在该处逐块为常平移的 $v$，由[局部响应 (10)](response.md#剩下的系数)分部积分得到
$$
       Q(u,v;F)=\int u_i\left(A_{ijab}\partial_{ab}v_j
                                       +B_{ija}\partial_a v_j\right)dx .
                                                                    \tag{4}
$$
$A$ 关于 $a,b$ 对称。$B$ 关于 $j,a$ 对称且在这两个指标上无迹。事实上，(9) 中的 $B^0,D^0$ 若在 $j,a$ 上与任意反对称矩阵或单位阵收缩，第二根速度成为相似速度，局部得分恒零。

若 $u,v$ 均在 $K$ 附近为零，$Q$ 对称。比较 (4) 与其形式伴随，得
$$
              A_{ijab}=A_{jiab},\qquad
              B_{ija}+B_{jia}=2\partial_b A_{ijab}.                 \tag{5}
$$
比较不同阶系数只需在外域各点让紧支测试任取二阶射流。利用 $B$ 的后两指标对称，分别换序相加减，有
$$
        B_{ija}=\partial_b D_{ijab},\qquad
        D_{ijab}=A_{ijab}+A_{iajb}-A_{jaib}.                        \tag{6}
$$
在 (6) 中令 $j=a$ 收缩，得
$$
          \partial_b M_{ib}=0,\qquad
                    M_{ib}=2A_{ikkb}-A_{kkib}.                      \tag{7}
$$

## 特殊共形速度只用来辨认一个收缩

定义
$$
          N_{ib}=2A_{ikkb}-A_{ibkk},\qquad
          J_{ib}=A_{ibkk}-A_{kkib},\qquad M=N+J .
$$
$J$ 对称无迹。取单位坐标中的特殊共形速度
$K_e(y)=2(e\cdot y)y-|y|^2 e$，则
$$
   2N_{ib}e_b
       = A_{ijab}\partial_{ab} K_e^j
       = C^0_{ijab}\partial_{ab} K_e^j
       = [\mathcal R(e_i,K_e)]_3 .                                \tag{8}
$$
中间一步用 $\partial_b K_e$ 是线性相似速度，故 $D^0_{ijab}$ 与 $\partial_a(\partial_b K_e^j)$ 收缩为零。最后一步的因子 $1/2$ 来自二次 Taylor 式。$\mathcal R(e_i,K_e)$ 恰是[齐次根的平移读数](palm.md#一枚根及局部速度) $A_1(e,e_i)$，已减均值。由[三阶递降 (2)](palm.md#根变换和递降)，
$$
             N=n\,I,\qquad n=\tfrac12\mathcal U .
$$
这里只用无迹部分的消失，不要求 $n=0$。这就证明 $M$ 对称，(7) 及 $\operatorname{tr}J=0$ 给出 (2)，同时得到
$$
                          \partial_b J_{ib}=-\partial_i n .         \tag{9}
$$

## 对调两对指标的差

尚需从伸缩速度 $u(x)=x$ 的恒等式读出 $M$。关键是
$$
   W_{ijab}=A_{ijab}-A_{abij}
                  =\tfrac13(J_{ij}\delta_{ab}-\delta_{ij}J_{ab}).   \tag{10}
$$
证明如下。$W$ 属于 $\Lambda^2(\operatorname{Sym}^2\mathbb R^3)$。一对指标收缩所得的部分正是 (10) 的右侧，因 $W_{ijaa}=J_{ij}$。减去这部分，得到两个无迹对称二阶张量空间的外平方。此空间是自旋一与自旋三之和。可直接按绕第三轴的权 $-2,-1,0,1,2$ 取两个不同权相加，所得重数为自旋三与自旋一的权重数之和。跨对收缩 $W_{ikkb}$ 取值于反对称二阶张量，对外平方的作用是两个无迹对称矩阵的交换子，非零，因而检测全部自旋一。这里 $A_{ikkb}$ 对 $i,b$ 对称，由 $N=n I$ 和 (5) 即得，故跨对收缩为零，(10) 的右侧也如此。

余下自旋三项在 (1) 中取自维数三的伸缩常数项。单位球表读数随其空间指标等变，因为点表分布各向同性，磁窗径向，且所有响应都是真场的局部函数。对各局部截断作旋转投影，按[平面谱锥的自旋界](spin.md)自旋三的伸缩根模至多 $b^{-7/2}$。任意幂快降的二幂尾用[带尾展开](spectrum.md#对有尾部的局部变量使用展开)吸收。因此它在三阶无贡献，证得 (10)。

## 伸缩检测平移通量

由 (4)、(6)，只把 $B$ 的导数分部积分，令 $u_i=x_i$，得到
$$
 Q(x,v;F)=
    -\int D_{ijai}\partial_a v_j\,dx
      +\int x_i\big(A_{ijab}-D_{ij(ab)}\big)\partial_{ab}v_j\,dx .    \tag{11}
$$
括号表示 $a,b$ 平均对称化。全部积分只在 $\partial v$ 的支撑上发生，和 $K$ 分离。第一项用 $D_{ijai}=N_{ja}=n\delta_{ja}$。第二项由 (10)，
$$
 A_{ijab}-D_{ij(ab)}
     =-\tfrac12(W_{iajb}+W_{ibja})
     =\tfrac16\left(\delta_{ia}J_{jb}+\delta_{ib}J_{ja}
                            -J_{ia}\delta_{jb}-J_{ib}\delta_{ja}\right).
$$
故第二项等于
$$
 \begin{aligned}
  &\tfrac13\int\left(x_a J_{jb}\partial_{ab}v_j
                  - x_i J_{ia}\partial_{aj}v_j\right)dx\\
  &=\tfrac13\int\left(-J_{ja}\partial_a v_j
        +x_a(\partial_j n)\partial_a v_j
        -x_i(\partial_i n)\operatorname{div}v\right)dx\\
  &=\tfrac13\int\left(-J_{ja}\partial_a v_j
                                      +2n\operatorname{div}v\right)dx .
 \end{aligned}
$$
第一步分部积分用 (9) 与 $\operatorname{tr}J=0$。第二步把 $n$ 上的导数移开，两种 $x\cdot\nabla\operatorname{div}v$ 项相消。合并 (11) 的两项，恰得
$$
                 Q(x,v;F)=-\tfrac13\int M_{ja}\partial_a v_j\,dx .
$$
代入[常平移的伸缩检验 (6)](response.md#有限表恒等式)，即 (3)。

## 可实现的磁观测

给定与 $K$ 分离的测试，(1) 的每一项由[局部投影 (2)](response.md#常数项对应一个分离插入)读出。$C^0$ 用平移与二次速度，$D^0$ 用两根线性速度。条件期望可按[得分公式 (2)](laplace.md#得分及其单格梯度有一致数据界)用同一批有限窗和确定速度测试积分。原格实现中先取局部表，读入自由态磁窗，最后对位置和噪声平均。每个固定表有全矩界，在原格取极限后再放大局部表并取 (1) 的常数项。因而 (3) 需要的仅是一族分离的原格磁测试，没有把连续坐标变形当作原格的精确对称性。

# 两个复高斯探针与普通根闭迹的协方差判据

本页给出[圆盘问题](disc.md)的另一个充分条件。它只需在实平面场上工作，不要求延拓成带一条形式额外轴的对数凹函数。有限维判据有三个等价写法，分别为混合导数界、二阶 Hermitian 矩阵的行列式界和乘法算子的两个奇异值之差。**这里只证明等价及其推论，尚未证明一般图上的判据。**

## 有限探针

设 $V=S\sqcup\{a,b\}$，$\xi$ 是协方差 $C$ 的中心圆复高斯向量，$C$ 实对称半正定且逐项非负。记 $X=\xi_a,\ Y=\xi_b$。先设 $C$ 正定，最后可处理[径向矩逼近](vertex-disk.md)所需的重复克隆。在 $S$ 取任意复数 $h_i$，置
$$
 p=\prod_{i\in S}(\xi_i+h_i),\qquad
 p_D=\prod_{i\in S\setminus D}(\xi_i+h_i),\qquad
 P(x,y)=\mathbb E[\,|p|^2|X+x|^2 |Y+y|^2\,].
$$
$P>0$，$x,y$ 可任取复数。对 $a$ 至 $b$ 的每条不重复顶点的有向路 $\gamma$，其内部点集为 $D(\gamma)\subseteq S$，边权积为 $C_\gamma$。取
$$
                           K=\sum_{\gamma:a\to b} C_\gamma\,
                                            \mathbb E|p_{D(\gamma)}|^2 .    \tag{1}
$$
直达边贡献 $C_{ab}\mathbb E|p|^2$。

对二阶 Hermitian 矩阵 $D$ 定义实线性映射
$$
     T(D)=\mathbb E\left[
        |p|^2 \big(g(X)^* D g(X)\big)\,g(Y)g(Y)^*
                    \right],\qquad g(z)=\binom{z}{1}.
$$
在以该高斯测度定义的复 $L^2$ 空间中，取
$$
  E=\operatorname{span}_{\mathbb C}\{p,Yp\},\qquad
  L=\sqrt{\|p\|^2\|Yp\|^2-|\langle p,Yp\rangle|^2}.
$$
在二维子空间 $E$ 上取乘法算子 $M_x f=(X+x) f$，值域允许是整个空间。以 $\sigma_1(x)\ge\sigma_2(x)$ 表示两个奇异值。

## 三种写法

下列条件等价。符号 $\partial_{x,u}$ 表示沿单位复数 $u$ 作实方向导数。
$$
 \begin{aligned}
 &\boxed{\quad P(x,y)\,|\partial_{x,u}\partial_{y,v}\log P(x,y)|
                      \le 2 K
             \quad \text{对每个 }x,y,\ |u|=|v|=1 .\quad}                  \tag{2}\\[2mm]
 &\boxed{\quad \det T(D)\ \ge\ K^2\det D
                       \quad \text{对每个 }\det D<0 \text{ 的 }D .\quad}   \tag{3}\\[2mm]
 &\boxed{\quad L\big(\sigma_1(x)-\sigma_2(x)\big)\le K
                           \quad \text{对每个 }x .\quad}                  \tag{4}
 \end{aligned}
$$
三式中右端均可取同一个任意非负常数替代 $K$。特别地，不需要 (3) 在正定 $D$ 上成立。

令 $l_x=(1,\bar x)^\mathsf T,\ D_x=l_xl_x^*$，有 $P=l_y^*T(D_x) l_y$。对 $x$ 沿 $u$ 作导数，置
$$
       D=\partial_{x,u}D_x-(\partial_{x,u}\log P)D_x.
$$
则 $\det D=-1$，且 $l_y^* T(D) l_y=0$。对 $\dot l_y=(0,\bar v)^\mathsf T$，
$$
    P\,\partial_{x,u}\partial_{y,v}\log P
         =2\operatorname{Re}(\dot l_y^* T(D) l_y),\qquad
     |\dot l_y^* T(D) l_y|^2=-\det T(D).
$$
第二式直接对基 $(l_y,\dot l_y)$ 算行列式。因此 (3) 给 (2)。

反过来，不定 $D$ 按正数缩放可取 $\det D=-1$。若 $\det T(D)\ge0$，(3) 已成立。否则 $D,T(D)$ 各有一圈零二次型的复射影方向。对前者，取不平行于 $(1,0)^\mathsf T$ 的一个这样的方向，使其正交补由某个 $l_x$ 张成。则 $D=\partial_{x,u}D_x+\lambda D_x$，其中 $|u|=1$、$\lambda$ 实。事实上在列矩阵 $(l_x,e_2)$ 下作逆合同，所得矩阵的右下元为零，行列式仍为 $-1$，故非对角元的模为一。再取 $l_y$ 为 $T(D)$ 的零方向，便有 $\lambda=-\partial_{x,u}\log P$。选择 $v$ 使上面的实部等于绝对值，由 (2) 得 (3)。

对于 (3) 与 (4)，先取 $D_{11}=1$，则 $g(X)^*Dg(X)=|X+x|^2-\lambda$，$\lambda>0$，且 $\det D=-\lambda$。在 $(Yp,p)$ 的 Gram 矩阵上计算有
$$
       \det T(D)=L^2(\sigma_1(x)^2-\lambda)(\sigma_2(x)^2-\lambda).
$$
除以 $\lambda$ 后对正的 $\lambda$ 求下确界，结果正是 $-L^2(\sigma_1(x)-\sigma_2(x))^2$。其余 $D_{11}\ne0$ 只须作非零实数缩放，$D_{11}=0$ 用连续性。证得等价。

对重复克隆，若探针 $X,Y$ 的方差仍严格正，有限多项式及 $P$ 可从 $C+\epsilon I$ 逼近。即使 $X=Y$，子空间 $E$ 仍为二维，检验只需 $P>0,\ L>0$。事实上上述等价证明没有用到 $X,Y$ 之间的独立变动。

用 $\rho=|p|^2d\Pr/\|p\|^2$ 表示抽去两个探针后重新归一的律，$\rho_x=|X+x|^2d\rho/\rho(|X+x|^2)$。另记 $m_\nu=\nu(Y), r_\nu^2=\nu(|Y-m_\nu|^2)$。则 (4) 的左侧平方也可写为
$$
       \|p\|^2 \|(X+x)p\|^2
          \left(|m_\rho-m_{\rho_x}|^2+(r_\rho-r_{\rho_x})^2\right).           \tag{5}
$$
直接以 $p/\|p\|,\ (Y-m_\rho)p/(r_\rho\|p\|)$ 作为 $E$ 的正交规范基，展开 $\operatorname{tr}(M_x^*M_x)-2\sqrt{\det(M_x^*M_x)}$ 即得。

## 对原自旋的推论

假设 (2) 对[高斯径向矩 (2)](vertex-disk.md#高斯径向矩)给出的协方差及克隆成立。更准确地，对给定有限图，令 $C=(m I-J/2)^{-1}$，将每点克隆 $m$ 次，克隆间协方差按原点对照抄。若对充分大的 $m$ 和每个不同克隆对 $a,b$，(2) 都在需要的复场处成立，则给定任意实平面场的原单位圆模型有
$$
          \boxed{\quad \operatorname{Cov}(s_i)\preceq
                                         \tfrac12 U_i I_2 .\quad}           \tag{6}
$$
$U_i$ 是[根闭迹避面权](disc.md#条件于镜面)，即在 $i$ 插入 $s_i\cdot s_i$ 后只留两标签经内部配对相接的部分，再除以原配分函数。没有镜面时直接要求这条路不用外场腿。于是若在所有所需图上都有 (2)，由[圆盘上的 (5)](disc.md#对数凹性给出的协方差界)得到任意有限反射图上单份普通根闭迹触面的概率至多 $\sqrt{K_{ii'}}$。

具体核对 (6)。将平面看成复数，记各点的真实场为 $h_i$，$u=Ch/2$。对高斯径向矩配分，完成平方后场相关的部分为
$$
       \exp(h^* C h/4)\,\mathbb E\prod_i |\xi_i+u_i|^{2m}.
$$
记第二项为 $P$，即把每点分成 $m$ 个标签的普通复高斯绝对平方矩。在每个标签插入的 $u$ 暂时允许独立变化。除去两个标签时，其余乘积的平方根取本页开头的 $p$，所以 (2) 给
$$
              \partial_{u_a,e}\partial_{u_b,e}\log P
                     \le 2K_{ab}/P
$$
对不同标签及任意实平面单位向量 $e$ 成立。同一标签 $a=b$ 时，令 $K_{aa}$ 为去掉该标签后的常数项。因为 $P$ 是该标签实平面场的二次函数且该方向的二阶导数为 $2K_{aa}$，同一上界也成立。

只将 $h_i$ 沿 $e$ 改动，$u_a$ 的改动系数为 $\lambda_a=C_{i,\pi(a)}/2\ge0$，$\pi(a)$ 是克隆对应的原点。于是对这一方向的对数配分二阶导数，上界为
$$
                   \frac{C_{ii}}{2}
                          +2\sum_{a,b}\lambda_a\lambda_b K_{ab}/P .
                                                                            \tag{7}
$$
另一方面，将 $h_i$ 改为原平面场加 $\sqrt t$ 乘一个形式正交单位向量，即把场 Gram 矩阵改为 $H+t e_i e_i^\mathsf T$。对高斯径向矩的对数配分在 $t=0$ 求一次导数，得到
$$
                   \frac{C_{ii}}4+\sum_{a,b}\lambda_a\lambda_b K_{ab}/P .
$$
确实，在[有向圈路展开](vertex-disk.md#有向圈和路)中求这一次导数，正好选择一条从 $a$ 到 $b$ 的路，删除它后余图为未加正交场的常数项。高斯矩和系数提取之间的固定阶乘在求比值时抵消。

令 $m\to\infty$，保持物理图与全部外场固定。[径向矩逼近](vertex-disk.md#高斯径向矩)的紧集绝对收敛同样适用于这里的实或形式场微分。左侧真实场的二阶导数趋于 $\operatorname{Var}(e\cdot s_i)$；形式正交场的 $t$ 导数趋于 $U_i/4$，见[圆盘平均](disc.md#一个确定的圆盘延拓)中两枚形式正交腿的计算。(7) 恰为该导数的两倍，故有 (6)。这一证明不要求两个探针以外的场形成单一共同方向。

## 一个只含降阶的充分条件

对任意全纯多项式 $q$，记
$$
   \mathcal G_Y(p,q)=L\big(\sigma_1-\sigma_2\big)
$$
其中两个奇异值改取自 $p\mapsto q,\ Yp\mapsto Yq$ 的线性映射。此时仍有 (5)，在右边把 $(X+x)p$ 换成 $q$。零多项式时定为零。置
$$
         q=\bar x p+\sum_{i\in S} C_{ai} p_{\{i\}} .
$$
则
$$
             L(\sigma_1(x)-\sigma_2(x))
                     \le C_{ab}\|p\|^2+\mathcal G_Y(p,q).                 \tag{8}
$$
事实上在全纯高斯空间，乘以 $X+x$ 与其伴随分别是乘法及 $\bar x+\sum_i C_{ai}\partial_{\xi_i}$，高斯分部积分直接给出。在任一有限维子空间上，其限制的 Gram 矩阵相差 $C_{aa} I$，乘法的那个更大。两特征值同时增加相同非负数只会缩小平方根之差。故用伴随的限制给上界。在 $p,Yp$ 上，伴随依次取到 $q,Yq+C_{ab}p$。用 (5) 下的正交规范基，额外一项是只在第二列非零的秩一矩阵，唯一非零奇异值为 $C_{ab}/r_\rho$。两个奇异值的差在加秩一矩阵时至多增加后者的奇异值，由奇异值的迹范数扰动界，或将秩一项逐倍加上并在简单正奇异值处求导即可。后一证明中两条导数绝对值之和由两组正交单位向量上的 Cauchy 不等式控制，重合情形先对初值作任意小的一般扰动即可。乘回 $L=r_\rho\|p\|^2$ 得 (8)。

由 (1) 按第一步分解，(4) 的充分条件为
$$
           \mathcal G_Y(p,q)
                  \le\sum_{i\in S} C_{ai}K_{ib}^{\,S\setminus\{i\}} .
                                                                            \tag{9}
$$
上标表示只允许使用那些内部点，余下的起点现在是 $i$。若 $S$ 为空，(8) 已经证明 (4)，因为 $q$ 与 $p$ 成比例。对每个单项 $p_{\{i\}}$，$\mathcal G_Y(p,p_{\{i\}})=\mathcal G_Y(p_{\{i\}},p)$ 由 (5) 对称，故恰可用小一阶的 (4)。尚不能以此对 $q$ 的各个分量求和，因为式 (5) 的标准差依赖 $q$ 的归一化，本文没有建立所需的次可加性。

# 真边界的伸缩链和共同权重

在[一次磁窗预测](boundary.md)的条件下，三维自由 XY 取 $\beta_\chi$，有非零全格距磁极限、标准柱曲率一致有界和 (C)。不要求 [(P)](grid.md) 或开壳磁记录已有分隔性。所有记录均指完备事件域，也可在各域取可数生成的标准 Borel 随机变量代表它。以下是条件推导，待复核。

## 追加一份内沿记录

取同心立方体，记
$$
   \mathcal I_s=\mathcal M(Q_s),\qquad
   \mathcal O_s=\mathcal M(\overline Q_s^{\,c}),\qquad
   \mathcal J_s=\sigma(P_{\mathcal I_s}L^\infty(\mathcal O_s)),
   \qquad \widetilde{\mathcal O}_s=\mathcal O_s\vee\mathcal J_s .
$$
$P$ 表条件平均。对任意 $s<t$，
$$
 \boxed{\quad
   \mathcal X_{s,t}:=\mathcal I_t\cap\widetilde{\mathcal O}_s
            =\mathcal J_s\vee\mathcal M(Q_t\setminus\overline Q_s),
         \qquad
   \mathcal J_t\subset\mathcal X_{s,t}.
      \quad}                                                        \tag{1}
$$
这就是原格整张开壳真角对固定磁窗的预测极限。[真壳投影 (5)](boundary.md#真壳和正交投影的乘积)已给第一个交，且由真外部嵌套及强极限有 $\widetilde{\mathcal O}_t\subset\widetilde{\mathcal O}_s$，故有最后的包含。用二点界切开跨面的磁窗，$\mathcal I_t$ 由 $\mathcal I_s$ 和开壳共同生成。预测到 $\widetilde{\mathcal O}_s$ 时，对内窗乘开壳窗，前者只要给定 $\mathcal J_s$，后者不变，故值得到 (1) 中的等式。

按伸缩识别 $\mathcal J_s$ 为同一状态 $X$ 的不同尺度实现 $X_s$，公共律为 $p$。这些状态构成平稳的对数尺度 Markov 链。确实 $\mathcal I_s$ 和 $\widetilde{\mathcal O}_s$ 在给定 $\mathcal J_s$ 后条件独立。给定若干个状态，各间隙的磁场也条件独立。可将一个状态改成
$$
                  X_s=\mathcal X_{s,2s}
$$
的代表，这时只取倍率至少二、各壳不重叠的尺度。因为追加的开壳连同内沿 $\mathcal J_s$ 已包含外沿 $\mathcal J_{2s}$，上述分隔仍成立。以下两种状态任选其一。也可平移中心并作格轴及内部正交变换。

由[开外部的识别](outside.md)，实际有 $\widetilde{\mathcal O}_s=\mathcal O_s$，故对 $s<t$，
$$
    \mathcal X_{s,t}=\mathcal I_t\cap\mathcal O_s
         =\mathcal J_s\vee\mathcal M(Q_t\setminus\overline Q_s)
         =\mathcal J_t\vee\mathcal M(Q_t\setminus\overline Q_s).
$$
最后一个等式是对偶方向，在 $\mathcal O_s$ 中把磁窗切成开壳和 $\mathcal O_t$ 两部分，再投到 $\mathcal I_t$。两端状态因此可借开壳磁记录互相确定。这仍未去掉任一端状态。

## 每一尺度的两份权

固定 $b\ge128$，$s_i=b^i$，$i=0,1,\ldots$。用原格 $Q_{s_i}$ 外第一整层真角，或用 $s_i$ 到 $2s_i$ 的整张真壳。每种 $X_{s_i}$ 的有界变量均可由相应真角强逼近，由[真边界内外层](boundary.md#强收敛)和 (1)。具体可先在状态上取可数稠密有界坐标，选保持公共上界的强逼近。按需可加可数多个已指定有界变量的逼近。

在原格令 $L_{i,a},M_{i,a}$ 分别是删去半径 $4s_i,s_i/2$ 处的穿壁键后，相应真角边缘相对原边缘的密度。沿共同子列取所有坐标和标记的联合弱极限 $X_{s_i},L_i,M_i$。由[两切口相乘](../smoothing/collar.md#两次拆边的同点相乘)及[自由盒反向密度](iterate.md)，
$$
 \begin{gathered}
     L_i,M_i\ge c,\qquad E L_i=1,\quad E M_i\le1,
             \qquad E[L_i M_i]\le C,\\
     u_i(x)=E[L_i\mid X_{s_i}=x],\qquad
     v_i(x)=\operatorname*{ess\,inf}(M_i\mid X_{s_i}=x),\\
     \int u_i v_i\,dp\le C .
 \end{gathered}                                                      \tag{2}
$$
第一份标记 $L_{i,a}$ 在真实律下一致可积，因为读数位于自由盒内，离盒壁有固定正隙。第二份标记 $M_{i,a}$ 暂不要求一致可积。记 $K$ 为 $(X_{s_i},X_{s_{i+1}})$ 对 $p\otimes p$ 的密度，它与 $i$ 无关。则
$$
                       K(x,y)\le C u_i(x)v_{i+1}(y).                 \tag{3}
$$
确实原格比较给出带标记的测度不等式
$$
 dP_{X_{s_i},L_i,X_{s_{i+1}},M_{i+1}}
       \le C l m\,dP_{X_{s_i},L_i}(x,l)\,
                            dP_{X_{s_{i+1}},M_{i+1}}(y,m).
$$
传极限先限标记紧支连续测试，再放开支撑。给定 $X_{s_{i+1}}$ 后，$X_{s_i}$ 与 $M_{i+1}$ 独立。因为前者的任意有界坐标收敛到磁场可测变量，给定外壳真角后的条件平均按 (1) 和[真外部强收敛](boundary.md#强收敛)，强收敛至给定外状态的条件平均。只用一层时，在原格给定外壳与给定整个外部相同，内状态读数严格位于内部。在极限中 $\mathcal I_{s_{i+1}}$ 与外部给定 $\mathcal J_{s_{i+1}}$ 后独立，故该条件平均只读 $\mathcal J_{s_{i+1}}$。与标记的有界连续函数相乘即得独立性。先积掉 $l$，再对 $m$ 取条件本质下确界，证明 (3)。两种取权的方向与[仅有内侧投影时](weight.md#一个内环的条件独立)相反。

## 正反两向的紧性

对 $0\le i<n$ 的 $\log u_i,\log v_i$ 分别取算术平均。这两族在 $L^2(p)$ 有界，因为本身下方有界，上方有一致指数矩。沿子列取两个弱极限，记为 $\log u,\log v$。第二族改用 $1\le i\le n$ 得到相同的弱极限。由 (2)、(3)，
$$
 \boxed{\quad u,v\ge c>0,\qquad
          K(x,y)\le C u(x)v(y),\qquad
                       \int uv\,dp\le C .
     \quad}                                                         \tag{4}
$$
确实核的对数上盖是闭凸条件，积分界由指数凸性及弱下半连续得到。亦可对内部及立方对称在对数上平均。此处只要求对已选倍率 $b$ 选同一份权，不要求一般倍率间的权完全相同。没有按不同尺度的任意两份标记来估计交叉积分。

令 $T f(y)=\int K(x,y)f(x)\,dp(x)$，$T^*$ 表按 $dp$ 对偶的反向条件平均。则
$$
       T:L^2((u/v)\,dp)\longrightarrow L^2((u/v)\,dp),\qquad
       T^*:L^2((v/u)\,dp)\longrightarrow L^2((v/u)\,dp)
$$
都是 Hilbert–Schmidt 算子。确实加权等距换元后，核的绝对值被 $C\sqrt{u(x)v(x)u(y)v(y)}$ 控制。常数函数在这两个空间中，且两个空间都连续嵌入真实 $L^1(p)$。特别若 $0\le c_n\le1$，$\int c_n\,dp\to0$，则 $M_{c_n}T^*$ 在反向空间的算子范数趋零。先在固定向量上用绝对连续性，再用紧性即可。

## 在原格是真壳，在极限只多一份预测

对任意 $s<t$，$X_{s,t}$ 给定时内部和远外部的磁窗条件独立。原格中若某个模型先验按**有限个有界、严格正、连续的磁窗似然乘积**加权，给定真壳后对任意其它固定有界连续磁窗函数的预测，也强收敛至给定 $X_{s,t}$ 后同样加权的预测。这是将 (1) 的强收敛分别用在分子、分母，分母极限几乎处处为正，预测一致有界。特别可在分段放大中把连续状态明确指定为开壳磁记录再加内沿 $\mathcal J_s$。没有证明所有外部模型赋值下的本质上确界随格距收敛。

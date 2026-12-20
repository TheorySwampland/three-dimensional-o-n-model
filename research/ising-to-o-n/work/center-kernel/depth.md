# 同一份中心读数距给定边界任意步

[半柱首层的熵与梯度](posterior.md)给出一个只读真实相邻层之和的测试。保持这个测试、参考柱及所有外侧长度不变，给定边界可以从紧贴处一直移到距它 $n$ 步。每向外一层，只给一侧时须保留的熵下界线性增加，梯度代价不变。若给出两侧，保留的熵可以很小。

## 一　两种边缘

以[后验复制](posterior.md#二复制一份后验)中的 $i=n$，取 $1\le n<L$，写
$$
  z=\frac{Z_{2L+2n+1}}{Z_{2L}},\qquad
  H_n=R_n-V_0,\qquad A_i=iR_i-(i-1)R_{i-1}.
$$
设 $\Pi$ 为长度 $2L+2n+1$ 的自由柱。自负向自由端起将左半柱编号为 $-L,\ldots,n$，右半柱取镜像号。两边记为 $X_i,X'_i$，故中央相邻两层为 $X_n,X'_n$。按[两层测试 (6)](posterior.md#四较长自由柱的中心两层)，用
$$
   \ell(X_n,X'_n)=z\,\mathbb E_G
      \frac{(A^*a_{n+1})(\sqrt\beta(X_n+X'_n)+G)}
           {(A^*d_n)(\sqrt\beta(X_n+X'_n)+G)}
$$
改变 $\Pi$，记 $\widehat\Pi=\ell\Pi$。其中 $A$ 为该文的对称高斯半核，$G$ 为独立标准高斯。$\ell$ 关于两半柱交换不变。令
$$
   \varepsilon_n=D(\widehat\Pi_{X_n,X'_n}\Vert\Gamma_{p_n,p_n}).
$$
有 $0\le\varepsilon_n\le2s_{n+1}$，且
$$
 \boxed{\begin{aligned}
    D(\widehat\Pi\Vert\Pi)&=2nR_n+V_n+\log z+\varepsilon_n,\\
    \Pi\big[|\nabla\sqrt\ell|^2\big]&\le2\beta s_{n+1}.
 \end{aligned}}                                                      \tag{1}
$$
第一行用 $\ell$ 只读中央两层，第二行的梯度对所有实层取，因而仍只在中央两层非零。

$\widehat\Pi$ 的左半柱律**恰等于**原长 $2L$ 柱的 $[-L,n]$ 路径边缘。事实上第 $n$ 层边缘为 $p_n$，此前的条件核对 $\widehat\Pi,\Pi$ 相同，也与原柱相同。右半柱按镜像同理。特别 $\widehat\Pi$ 中每个 $X_i,X'_i$ 的边缘均为 $p_i$。

## 二　只给一侧

取 $0\le r\le n$，置 $i=n-r,\ k=2r+1$。记
$$
   \mathcal E_r^-=D(\widehat\Pi\Vert\Pi)
                      -D(\widehat\Pi_{X_i}\Vert\Pi_{X_i}).
$$
它等于给定 $X_i$ 后的条件相对熵按 $p_i$ 平均，也等于给定从负向端一直到 $X_i$ 的所有实层后的平均条件相对熵。此时条件概率只需从 $X_i=x$ **向内走**，即用紧贴 $x$ 的真实半柱，走到中央对中的第一张层需 $r$ 步。右半的给定方式完全对称。

**定理。** 对所有 $r$ 同时有
$$
 \boxed{\quad
     \mathcal E_r^-=
       2\sum_{l=i+1}^n A_l+V_n+\varepsilon_n
                        -p_i\log(d_i/d_{i+k})
         \ \ge\ k H_n .
 \quad}                                                             \tag{2}
$$
确实 $\Pi_{X_i}$ 的密度是 $z^{-1}d_i d_{i+k}$，$\widehat\Pi_{X_i}$ 的密度是 $a_i d_i$。代回 (1) 得等式，使用 $0R_0=0$。再用[中心自耦合 (3)](../center-time/reverse.md#同一对路径的两个相对熵)的
$p_i\log(d_i/d_{i+k})\le kV_0$，以及 $nR_n-iR_i\ge rR_n,\ V_n\ge R_n$ 即得下界。

具体写 $\Pi_x$ 为给定 $X_i=x$ 的条件律，在其中
$$
       f_{r,x}=\frac{\ell}{\Pi_x\ell}
                        =\frac{\ell\,d_{i+k}(x)}{z\,a_i(x)} .
$$
这是 $\widehat\Pi$ 在相同条件下的密度，仍只需要 $x$ 和中央两层。对每个 $r\ge1$，
$$
 \boxed{\qquad
    \int\operatorname{Ent}_{\Pi_x}(f_{r,x})\,dp_i(x)\ge k H_n,\qquad
    \int \Pi_x|\nabla\sqrt{f_{r,x}}|^2\,dp_i(x)\le2\beta s_{n+1}.
 \qquad}                                                            \tag{3}
$$
第二式直接把归一化分母和条件边缘权消掉，代入 (1)。$r=0$ 时只在第二个变量上取梯度，右侧可减半，即为[首层结果](posterior.md#一参考概率与观测)。

逐次扩大距给定面的距离，平均条件熵 $\mathcal E_r^-$ 不减，因为只给出更外一层时第一项不变，第二项经由共同的向外条件核只会减小。(2) 是每个 $r$ 的整体下界，未将其直接作差得到逐层下界。

## 三　两侧都给出

令 $B_r=(X_i,X'_i)$，并记
$$
 \mathcal E_r^{\pm}=D(\widehat\Pi\Vert\Pi)
                      -D(\widehat\Pi_{B_r}\Vert\Pi_{B_r}).
$$
则
$$
 \boxed{\begin{aligned}
 \mathcal E_r^--\mathcal E_r^{\pm}
       &\ge V_{T^k}(p_i)-p_i\log(d_i/d_{i+k}),\\
 0\le\mathcal E_r^{\pm}
       &\le 2\sum_{l=i+1}^n A_l+V_n+\varepsilon_n-V_{T^k}(p_i).
 \end{aligned}}                                                      \tag{4}
$$
确实，给定 $X_i=x$ 后 $X'_i$ 的参考条件律是
$$
        \nu_{x,k}(dy)=\frac{T^k(x,y)d_i(y)}{d_{i+k}(x)}d\sigma(y).
$$
因此第一行左侧为 $D(\widehat\Pi_{B_r}\Vert p_i(dx)\nu_{x,k}(dy))$。在保持两边缘都是 $p_i$ 的条件下，该熵的最小值正是第一行右侧，这由[后验复制 (2)](posterior.md#二复制一份后验)的证明将转移换成 $T^k$ 得出。代入 (2) 即得第二行。

在[共用窗口 (4)](window.md#二所有长度共用同一批层距)的指标 $n$ 上，取 $0\le r\le (2n-1)/4$。有 $k\le2i$，故[固定边缘的时间凹性 (5)](../center-time/concave.md#真实端点和共同斜率)给
$V_{T^k}(p_i)\ge k R_i$。在这些指标上，$V_n-R_n+\varepsilon_n\le C\epsilon H_n$，且 $n(R_n-R_i)\le C r\epsilon H_n$。所以
$$
     \boxed{\quad
            \mathcal E_r^-\ge kH_n,\qquad
            \mathcal E_r^{\pm}\le C k\epsilon H_n
          \qquad (0\le r\le(2n-1)/4).
     \quad}                                                         \tag{5}
$$
确实 (4) 第二行用 $kR_i$ 代入后，剩下 $(2n+1)(R_n-R_i)+V_n-R_n+\varepsilon_n$。若沿同阶自由柱存在中心异常，则 $\epsilon=\log^{-\alpha}L,\ 0<\alpha<1$ 可在 $1/n$ 权的相对比例趋一的指标上使用，全部 $r$ 共用相同的 $n$。在 $r=0$ 时，两层已给出，$\mathcal E_0^{\pm}=0$。

## 四　任意深度的一个判据

只要在每个充分大的 $L$ 上，能在 $\sum 1/n\ge c\log L$ 的一批 $n$ 中各取一个 $0\le r\le n$，使第二节的平均条件熵受
$$
   \mathcal E_r^-\ \le\
       C k\log^\theta(2L)\int\Pi_x|\nabla\sqrt{f_{r,x}}|^2\,dp_i(x)
        + C k,\qquad \theta<1
$$
控制，就足以排除固定中心异常。和[半柱首层判据](posterior.md#五两种充分条件)一样，邻步平方项除以 $H_n$ 后可小至 $\log^{-\alpha} L$，$\theta<\alpha<1$，与 (3) 合用即得。条件概率 $\Pi_x$ 中计算测试只需中央两层，对应的是给定一侧整层，另一侧仍有长的真实自由延伸。若改成两边给定，(5) 显示对应的熵可能已经失去主项，不能直接替代。
